#!/usr/bin/env python3
"""Original sound kit (numpy only), shaped after the measured spectra of the reference style.
  make_sfx.py outdir"""
import sys,os,numpy as np,scipy.signal as ss,scipy.io.wavfile as wf
SR=44100;r=np.random.default_rng(5)
def bp(y,a,b,o=2):return ss.sosfilt(ss.butter(o,[a,b],'band',fs=SR,output='sos'),y)
def noise(s,a,b):
    y=bp(r.normal(size=int(s*SR)),a,b);return y/np.abs(y).max()
def env(s,x,y,p=1):return np.interp(np.arange(int(s*SR))/SR,x,y)**p
def sub(s,f0,f1,d):
    t=np.arange(int(s*SR))/SR;f=f1+(f0-f1)*np.exp(-t/.12)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/d)*np.minimum(1,t/.012)
def save(o,n,y):
    k=int(.01*SR);y=np.array(y);y[-k:]*=np.linspace(1,0,k);wf.write(f'{o}/{n}.wav',SR,(y/np.abs(y).max()*.9*32767).astype('int16'))
def kit(o):
    os.makedirs(o,exist_ok=True)
    # opening hit: 45 to 34 Hz body, short bright attack
    y=sub(1.0,58,36,.2);a=noise(.25,900,14000)*env(.25,[0,.004,.03,.12,.25],[0,1,.25,.12,0]);y[:len(a)]+=.8*a;save(o,'hit',y)
    save(o,'boom',sub(1.1,56,39,.24))                                   # keyword landing
    save(o,'drop',sub(.75,74,44,.2))                                     # soft sub under a keyword
    s=.75;save(o,'rumble',noise(s,24,95)*env(s,[0,.12,.4,s],[0,.9,1,0])+.12*noise(s,600,9000)*env(s,[0,.08,.16,s],[0,1,.2,0]))   # pan
    s=.27;y=np.zeros(int(.85*SR));a=noise(s,5000,17000)*env(s,[0,.12,.22,s],[0,.55,1,0],1.3);y[:len(a)]+=a;b=sub(.6,64,48,.13);i=int(.2*SR);y[i:i+len(b)]+=.95*b;save(o,'scroll',y)  # air, then thud
    s=.6;y=noise(s,280,520)*env(s,[0,.24,.3,.42,s],[0,1,.6,.1,0],1.2)+.95*noise(s,430,900)*env(s,[0,.2,.44,.52,s],[0,.1,1,.3,0],1.2)+.25*noise(s,2000,6000)*env(s,[0,.25,s],[0,1,0]);save(o,'zoom',y)
    s=.8;save(o,'swap',noise(s,260,1900)*env(s,[0,.42,.55,s],[0,1,.7,0],1.8)+.3*noise(s,4000,14000)*env(s,[0,.45,s],[0,1,0],1.6))
    s=.95;save(o,'shimmer',noise(s,9000,18000)*env(s,[0,.1,.3,.5,s],[0,.45,1,.55,0],1.4)+.25*noise(s,2200,5000)*env(s,[0,.3,.5,s],[0,1,.2,0]))
    s=.14;save(o,'tick',noise(s,6000,17000)*env(s,[0,.004,.03,s],[0,1,.45,0],1.4))
if __name__=='__main__':kit(sys.argv[1])
