# base video: the Flow clips cut in order, scaled to 1080x1920, 30 fps, stretched to each scene's length
import json, subprocess, os
R = '/home/claude/mq-media/footage'
C = {1: f'{R}/family/ep01/ep01-s1-home.mp4', 2: f'{R}/flow-test/flow-test-01.mp4', 3: f'{R}/family/ep01/ep01-s3-backseat.mp4',
     4: f'{R}/family/ep01/ep01-s4-dropoff.mp4', 5: f'{R}/family/ep01/ep01-s5-checkin.mp4', 6: f'{R}/family/ep01/ep01-s6-gate.mp4'}
tl = json.load(open('work/tl.json')); S = {s['k']: s for s in tl['scenes']}; FPS = 30
e = lambda k: S[k]['t0'] + S[k]['dur']
ZARA = 'crop=340:604:120:300,'                       # punch-in on Zara: hides the extra people in the background at 1.6-3.2 s
# (clip, in, out, start on timeline, end on timeline, extra filter)
SEG = [
 (1, 0.0, 1.5, 0, 1.5, ''), (1, 1.5, 3.3, 1.5, 3.3, ZARA), (1, 3.3, 6.0, 3.3, e(1), ''),
 (2, 0.0, 7.2, S[2]['t0'], e(2), ''),
 (3, 0.0, 5.0, S[3]['t0'], e(3), ''),
 (3, 4.6, 8.0, S[4]['t0'], S[4]['t0'] + 6.4, ''),
 (4, 0.0, 8.0, S[4]['t0'] + 6.4, e(5), ''),
 (5, 0.8, 7.6, S[6]['t0'], e(6), ''),
 (6, 3.5, 6.9, S[7]['t0'], e(7), ''),
 ('still', 6.9, 0, S[8]['t0'], tl['total'], ''),
]
os.makedirs('work/seg', exist_ok=True); lst = []
for i, (c, a, b, t0, t1, fx) in enumerate(SEG):
    n = round(t1 * FPS) - round(t0 * FPS); out = f'work/seg/{i:02d}.mp4'; lst.append(out)
    if c == 'still':   # blurred, darker last frame of the gate shot (before the sign comes back) under the end cards
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-i', C[6], '-frames:v', '1', 'work/still.png']; subprocess.run(cmd, check=True)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', 'work/still.png', '-vf', 'scale=1080:1920:flags=lanczos,gblur=sigma=18,eq=brightness=-0.12,format=yuv420p',
               '-r', '30', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', out]
    else:
        sp = (b - a) / (n / FPS)                    # < 1 = slow motion
        mi = f',minterpolate=fps={FPS}:mi_mode=blend' if sp < 0.92 else f',fps={FPS}'
        vf = f'{fx}scale=1080:1920:flags=lanczos,setpts=(PTS-STARTPTS)/{sp:.5f}{mi},tpad=stop_mode=clone:stop=20,format=yuv420p'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', C[c], '-an', '-vf', vf, '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', out]
        print(i, c, a, b, 'speed', round(sp, 2), 'frames', n)
    subprocess.run(cmd, check=True)
open('work/seg/list.txt', 'w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in lst))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/seg/list.txt', '-c', 'copy', 'work/base.mp4'], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', 'work/base.mp4'], capture_output=True, text=True).stdout, round(tl['total'] * FPS))
