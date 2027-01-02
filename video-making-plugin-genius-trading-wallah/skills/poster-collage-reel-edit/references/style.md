# Measured style (12 s reference, 30 fps, 10 scenes)
The reference shows this animation on a monitor in a dark room. That mock-up is NOT part of the style: deliver the animation full frame.

## Rhythm
The user wants the reference speed below, with softer motion than the reference: every word, graphic and transition takes 0.7 s in and 0.7 s out (`anim`), with gentle easing, at 60 fps with motion blur. The frame counts below are the reference's own.
10 scenes in 11.9 s. Scenes last 0.9-1.4 s; the final shot holds 0.8 s after the last word. No hard cuts at all. Transitions take 10-16 frames and start in the pause before a phrase, or on its first word. Background order: paper, paper, black, paper, sage, sage, black, black, black, black. Light opens, black carries the serious ending.

## Colour
Paper about #EFEFE6 centre to #C2C1B8 edge, sage #C9CDBF to #9FA396, black #000, ink #0C0D0B, text on black #F4F4F2. One accent: emerald #007A43 (dark version #003A20 for boxes, #405548 for ghost words on black). Pictures black and white, with ONE full-colour picture in the reel as a surprise. Colours were read from a filmed screen, so treat them as close, not exact.

## Type
Roboto, tracking -5%. Small line regular 400, about 88 px at 1080 wide, lower case, no punctuation. Key word 1.4-1.6x bigger, second line, shifted sideways so the lines are not aligned. Bold 700 only for the strongest words. Text sits in the upper or middle third, never in one fixed place. Micro text (labels, dates, tags) is decoration at 20-32 px: write real words from the topic.

## Word animation
On the spoken time (within 1 frame) each word goes from opacity 0, blur 14 px and 22 px low to sharp in 5 frames. Words stay until the scene ends. No bounce, no highlight colour, no karaoke.

## Picture animation
Main cut-out rises from below with a strong ease-out in 0.6 s, circle grows with it. Then small parts appear one by one every 1-2 frames: ring draws, badge, label, small dot pops, barcode grows from the left. After that everything drifts slowly (about 1.2% zoom per second). Nothing is ever fully still.

## Transitions
| Name | What happens | Frames | Sound |
|---|---|---|---|
| pan | old poster slides left, blurs, fades; new one comes from the right | 15 | low rumble 24-95 Hz |
| scroll | both posters move up as one strip with vertical blur | 12 | air whoosh, then 50 Hz thud on landing |
| zoom | camera flies through the text while black turns to paper | 12 | mid whoosh rising 320 to 600 Hz |
| swap | cut-outs sink and fade, the green circle stays, new cut-out enters | 12 | wide whoosh 0.3-2 kHz |
| iris | green circle grows until the screen is green, then black | 14-16 | airy shimmer 9-18 kHz |
| lift | old picture moves up and fades, new one rises, frame stays | 10 | none, or a sub drop on the key word |
| push | camera pushes into the same picture, only the text changes | 10-13 | none, boom on the last key word |
Use at least five different ones; never the same one three times in a row. `iris` once, going into the dark part. `push` for the last line.

## Layout recipes
1. Hero on circle: circle behind the head or object, dotted ring, badge top left, title block top right, barcode bottom left.
2. Giant blurred word behind, green rectangle, tilted object, selection handles.
3. Black, texture object cut by the top left corner, thin arc bottom right.
4. Tiny figure on a tall dark green box, lots of empty paper.
5. Large people or object from the bottom edge over a big circle, tag bottom left.
6. Full-colour character over the same circle, second small circle top right.
7. Black, picture rising from the bottom, two frame corners, small logo label.
8. Black, profile or object with two rows of ghost words behind it, then push in.

## Sound
Voice is clearly the loudest: effects peak 14-24 dB below it. No music. Opening hit at 0.00, one sound per transition, a sub hit on one key word near the middle and a 40 Hz boom with a 1 s tail on the last key word. About 11 effects in 12 s. No clicks or pops on words. Master -14 LUFS, true peak about -1.5 dBTP.
