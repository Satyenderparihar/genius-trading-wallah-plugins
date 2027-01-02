#!/usr/bin/env python3
"""Poster-collage reel editor.
  poster_reel.py analyze in.mp4 work [lang]     words.json, keep.json, sheet.jpg
  poster_reel.py cutout in.jpg out.png          remove the background of a picture
  poster_reel.py grab in.mp4 SECONDS out.png    still of the speaker, background removed
  poster_reel.py check|stills|render plan.json
Times in plan.json are seconds in the SOURCE video; cuts are mapped automatically."""
import sys,os,json,re,base64,queue,subprocess as sp,tempfile
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));AS=os.path.join(HERE,'..','assets');FPS,W,H,SR=30,1080,1920,44100
KINDS=('pan','panback','scroll','zoom','swap','push','iris','lift')
LAYERS=('circle','rect','image','ghost','ring','line','corner','dots','handles','barcode','badge','tag','label')
SND={'pan':'rumble','panback':'rumble','scroll':'scroll','zoom':'zoom','swap':'swap','push':None,'iris':'shimmer','lift':None}
LV={'hit':-12,'boom':-16,'drop':-17,'rumble':-18,'scroll':-16,'zoom':-18,'swap':-17,'shimmer':-18,'tick':-24}  # peak dB relative to voice peak (reference: -14 to -24)
def run(c):
    r=sp.run(c,capture_output=True,text=True)
    if r.returncode:sys.exit('command failed: '+' '.join(map(str,c[:6]))+'\n'+r.stderr[-2000:])
    return r.stdout
def dur(p):return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def pcm(p,sr=SR):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'float32')
def analyze(src,out,lang='hi'):
    os.makedirs(out,exist_ok=True);D=dur(src);a=pcm(src,16000)
    if not len(a):sys.exit('This file has no audio')
    n=320;db=np.array([20*np.log10(np.sqrt((a[i:i+n]**2).mean())+1e-7) for i in range(0,len(a)-n,n)]);loud=db>np.percentile(db,90)-26;k=[];s=None
    for i,v in enumerate(list(loud)+[False]):
        if v and s is None:s=i
        if not v and s is not None:
            if i-s>=3:k.append([max(0,s*.02-.08),min(D,i*.02+.12)])
            s=None
    m=[]
    for x in k:                                             # pauses up to about 1 s stay: the transitions live in them
        if m and x[0]-m[-1][1]<.8:m[-1][1]=x[1]
        else:m.append(x)
    m=[[round(x,2),round(y,2)] for x,y in m];json.dump(m,open(f'{out}/keep.json','w'))
    from faster_whisper import WhisperModel
    mod=None
    for name in('large-v3-turbo','medium','small'):
        try:mod=WhisperModel(name,compute_type='int8');break
        except Exception as x:print(f'model {name} not available ({type(x).__name__}), trying a smaller one')
    if mod is None:sys.exit('No speech model could be loaded, try again in a few minutes')
    g,_=mod.transcribe(a,language=lang,word_timestamps=True,condition_on_previous_text=False)
    w=[[round(z.start,2),round(z.end,2),z.word.strip()] for x in g for z in x.words or []]
    for z in w:                                             # a word that seems to start inside a pause really starts after it
        i=int(z[0]/.02);e=min(len(loud),int(z[1]/.02));gap=0
        for j in range(i,e):
            if loud[j]:
                if gap>=9 or (gap>=4 and j-gap==i):z[0]=round(j*.02,2)
                gap=0
            else:gap+=1
    json.dump(w,open(f'{out}/words.json','w'),ensure_ascii=False)
    print(f'{D:.2f}s -> {sum(y-x for x,y in m):.2f}s\nkeep',m,'\n'+' '.join(f'{z[2]}@{z[0]}' for z in w))
    if 'video' in run(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',src]):run(['ffmpeg','-v','error','-y','-i',src,'-vf',f'fps={min(4,24/D)},scale=240:-2,tile=6x4','-frames:v','1',f'{out}/sheet.jpg'])
def cutout(src,dst):
    from PIL import Image
    from rembg import remove,new_session
    i=Image.open(src).convert('RGB');i.thumbnail((2000,2000));o=remove(i,session=new_session('isnet-general-use'));b=o.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()
    if not b:sys.exit('Nothing left after the cut-out, use another picture')
    o.crop(b).save(dst);print(dst,o.crop(b).size)
def load(pp):
    P=json.load(open(pp));base=os.path.dirname(os.path.abspath(pp));ab=lambda f:f if os.path.isabs(f) else os.path.join(base,f);bad=[];warn=[]
    P['source']=ab(P['source']);P['out']=ab(P.get('out','reel.mp4'))
    if not os.path.exists(P['source']):sys.exit('source not found: '+P['source'])
    K=P['keep']=[[round(a*FPS)/FPS,round(b*FPS)/FPS] for a,b in P.get('keep') or [[0,dur(P['source'])]]];tail=P.get('tail',.8);P['voice']=sum(b-a for a,b in K);P['total']=P['voice']+tail
    def f(t):
        acc=0
        for a,b in K:
            if t<a:return acc
            if t<=b:return acc+t-a
            acc+=b-a
        return acc
    P['map']=f;P.setdefault('pace',1.0);P.setdefault('anim',.7);P.setdefault('fps',60)
    for i,s in enumerate(P['scenes']):
        n=f'scene {i}';s['at']=f(s['at']);s.setdefault('bg','paper');s.setdefault('layers',[]);s.setdefault('in','pan')
        if s['in'] not in KINDS:bad.append(f'{n}: unknown "in" {s["in"]}');continue
        s['tdur']=s.get('tdur',P['anim']);s['t0']=s['at']-s.get('lead',.3) if i else -.07
        pt=(P['scenes'][i-1].get('text') or {}).get('t') if i else None
        if pt and 'lead' not in s:s['t0']=min(s['at']+.12,max(s['t0'],pt[-1]+.38))         # let the last word land first
        if i and s['at']-P['scenes'][i-1]['at']<.6:warn.append(n+' comes less than .6 s after the one before')
        if i and s['at']-P['scenes'][i-1]['at']>3.6:warn.append(n+f': the scene before it stays {s["at"]-P["scenes"][i-1]["at"]:.1f} s, split it')
        for l in s['layers']:
            if l.get('type') not in LAYERS:bad.append(f'{n}: unknown layer {l.get("type")}')
            if l.get('type')=='image':
                l['src']=ab(l['src'])
                if not os.path.exists(l['src']):bad.append(f'{n}: picture not found {l["src"]}')
                else:l['src']='data:image/png;base64,'+base64.b64encode(open(l['src'],'rb').read()).decode()
        T=s.get('text')
        if T:
            T.setdefault('align','left');T.setdefault('x',W/2 if T['align']=='center' else 120);T.setdefault('y',420);c=0
            for L in T['lines']:
                k=L.get('key');L.setdefault('size',136 if k else 88);L.setdefault('weight',700 if k=='bold' else 400);c+=len(L['s'].split())
            for a,b in zip(T['lines'],T['lines'][1:]):a.setdefault('gap',b['size']*.92)
            T['lines'][-1].setdefault('gap',0)
            if len(T.get('t',[]))!=c:bad.append(f'{n}: "t" needs {c} times, one per word, got {len(T.get("t",[]))}')
            else:T['t']=[f(x) for x in T['t']]
            if c>6:warn.append(f'{n}: {c} words, reference has 2 to 5')
            nx=P['scenes'][i+1] if i+1<len(P['scenes']) else None
            if nx and not bad and T['t'][-1]+.3>f(nx['at'])+.1:warn.append(f'{n}: last word has almost no time before the next scene')
    pics=[(l['src'],i) for i,s in enumerate(P['scenes']) for l in s['layers'] if l.get('type')=='image']
    for a,(x,i) in enumerate(pics):
        if any(x==y and j<i for y,j in pics[:a]) and P['scenes'][i]['in']!='push':warn.append(f'scene {i}: this picture was already used, find a new one')
    for x in bad:print('ERROR',x)
    for x in warn:print('warn ',x)
    if bad:sys.exit(1)
    return P
def cues(P):
    C=[(0,'hit')]
    for i,s in enumerate(P['scenes']):
        k=s.get('sfx',SND[s['in']] if i else None)
        if k:C.append((max(0,s['t0']+(P['anim']-.4)*(.9 if k=='scroll' else .4)),k))   # peak or landing falls with the picture
        for x in s.get('hits',[]):C.append((P['map'](x[0]),x[1]))
    return sorted(C)
def audio(P,out):
    import scipy.io.wavfile as wf
    N=int(P['total']*SR);v=pcm(P['source']);y=[];fd=int(.008*SR)
    for a,b in P['keep']:
        n=int(round((b-a)*SR));s=np.array(v[int(a*SR):int(a*SR)+n]);s=np.pad(s,(0,n-len(s)))
        if n>2*fd:s[:fd]*=np.linspace(0,1,fd);s[-fd:]*=np.linspace(1,0,fd)
        y.append(s)
    v=np.concatenate(y);v=np.pad(v,(0,max(0,N-len(v))))[:N];a=tempfile.mktemp('.wav');b=tempfile.mktemp('.wav');wf.write(a,SR,v.astype('float32'))
    run(['ffmpeg','-v','error','-y','-i',a,'-af','highpass=f=75,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,loudnorm=I=-15:TP=-2:LRA=5','-ar',str(SR),b]);v=pcm(b)[:N];v=np.pad(v,(0,N-len(v)));mix=v.copy();pk=np.abs(v).max() or 1
    C=cues(P) if P.get('sfx',True) else []
    for t,k in C:
        q=k if k.endswith('.wav') else os.path.join(P.get('sfx_dir') or os.path.join(AS,'sfx'),k+'.wav')
        if not os.path.exists(q):q=os.path.join(AS,'sfx',k+'.wav')
        s=pcm(q);s=s/np.abs(s).max()*pk*10**(LV.get(k,-15)/20);i=int(t*SR);s=s[:max(0,N-i)];mix[i:i+len(s)]+=s
    if P.get('music'):
        m=pcm(P['music']['file']);m=np.tile(m,N//len(m)+1)[:N].copy();m[-SR:]*=np.linspace(1,0,SR);rv=np.sqrt((v[np.abs(v)>.01]**2).mean());mix+=m/np.sqrt((m**2).mean())*rv*10**(-P['music'].get('below_voice_db',18)/20)
    wf.write(a,SR,mix.astype('float32'));j=sp.run(['ffmpeg','-hide_banner','-i',a,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',j)[-1])
    run(['ffmpeg','-v','error','-y','-i',a,'-af',f'volume={-14-I+.3:.2f}dB,alimiter=limit=0.72:level=false:attack=2:release=60','-ar',str(SR),'-c:a','pcm_s16le',out]);return C
def worker(P,ts,q):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H});g.goto('file://'+os.path.abspath(os.path.join(AS,'stage.html')))
        g.evaluate('P=>init(P)',{'scenes':P['scenes'],'accent':P.get('accent'),'pace':P['pace'],'anim':P['anim'],'fps':P['fps']})
        for t in ts:q.put(base64.b64decode(g.evaluate('t=>draw(t)',t).split(',')[1]))
        b.close()
def stage(P,ts,cb):
    """draws the frames in parallel, hands them over in order"""
    import multiprocessing as mp
    P={k:v for k,v in P.items() if k!='map'};n=min(len(ts),max(1,min(6,os.cpu_count() or 2)));Q=[mp.Queue(12) for _ in range(n)];J=[mp.Process(target=worker,args=(P,ts[k::n],Q[k]),daemon=True) for k in range(n)]
    for j in J:j.start()
    for i in range(len(ts)):
        while True:
            try:cb(i,Q[i%n].get(timeout=5));break
            except queue.Empty:
                if J[i%n].exitcode:sys.exit('drawing stopped, see the message above')
    for j in J:j.join()
def render(P):
    wav=tempfile.mktemp('.wav');C=audio(P,wav);open(os.path.splitext(P['out'])[0]+'_cues.txt','w').write('\n'.join(f'{t:7.2f}  {k}' for t,k in C));F=P['fps'];n=round(P['total']*F)
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(F),'-i','-','-i',wav,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',P['out']],stdin=sp.PIPE)
    def cb(i,j):
        e.stdin.write(j)
        if i%150==0:print(f'{i}/{n}',flush=True)
    stage(P,[i/F for i in range(n)],cb);e.stdin.close()
    if e.wait():sys.exit('encoder failed')
    print('done',P['out'],sp.run(['ffmpeg','-hide_banner','-i',P['out'],'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-330:])
def stills(P):
    from PIL import Image
    import io
    S=P['scenes'];T=[min((S[i+1]['t0'] if i+1<len(S) else P['total'])-.05,max([s['at']]+(s.get('text') or {}).get('t',[]))+.5) for i,s in enumerate(S)];I=[]
    stage(P,T,lambda i,j:I.append(Image.open(io.BytesIO(j)).convert('RGB').resize((360,640))));c=min(5,len(I));o=Image.new('RGB',(c*366,-(-len(I)//c)*646),'#888')
    for i,x in enumerate(I):o.paste(x,(i%c*366,i//c*646))
    d=os.path.splitext(P['out'])[0]+'_stills.jpg';o.save(d,quality=90);print(d)
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2:sys.exit(__doc__)
    if a[0]=='analyze':analyze(*a[1:4])
    elif a[0]=='cutout':cutout(a[1],a[2])
    elif a[0]=='grab':
        j=tempfile.mktemp('.png');run(['ffmpeg','-v','error','-y','-ss',a[2],'-i',a[1],'-frames:v','1',j]);cutout(j,a[3])
    else:
        P=load(a[1])
        if a[0]=='check':print(f"plan ok: {P['total']:.2f}s, {len(P['scenes'])} scenes, {len(cues(P))} sounds")
        elif a[0]=='stills':stills(P)
        elif a[0]=='render':render(P)
        else:sys.exit(__doc__)
