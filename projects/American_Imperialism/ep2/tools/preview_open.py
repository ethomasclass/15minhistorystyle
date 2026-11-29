"""Ep 2 cold open preview: the long 'open' move (santiago.py, OPEN_SEC=34) + chapter 1 narration + Ellis's "Gate Open" cue,
mixed by the Ep 1 rules (LESSONS_EP1 section 7 / R10): the bed level-matched to -32 LUFS from its measured loudness, ducked
about 6 dB under the voice by a sidechain compressor whose key is padded (so the music isn't cut when the voice stops),
the whole thing normalised to -14 LUFS.
  python -X utf8 tools/preview_open.py [video.mp4]
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
EP2 = os.path.abspath(os.path.join(HERE, '..'))
VID = sys.argv[1] if len(sys.argv) > 1 else \
    'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/ep2_preview/santiago_long/santiago_open_long_960.mp4'
VOICE = os.path.join(EP2, 'public', 'audio', 'ch01_the_gate.wav')
CUE = os.path.join(EP2, 'music', 'Gate Open.mp3')
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/preview_ch01_open_with_cue.mp4'
VOICE_AT = 2.0          # the move and the music establish for 2 s before the first word (cue_times.json: E2_T1a pre 2.0)
BED_LUFS, MASTER_LUFS = -32.0, -14.0


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout)


vd = dur(VID)
gain = BED_LUFS - lufs(CUE)
fade = 2.0
fc = (f'[1:a]adelay={int(VOICE_AT * 1000)}|{int(VOICE_AT * 1000)},apad,atrim=0:{vd:.3f},asplit=2[v][key];'
      f'[2:a]volume={gain:.2f}dB,atrim=0:{vd:.3f},afade=t=in:d=0.6,afade=t=out:st={vd - fade:.3f}:d={fade}[bed];'
      f'[bed][key]sidechaincompress=threshold=0.02:ratio=4:attack=80:release=600:makeup=1[duck];'
      f'[v][duck]amix=inputs=2:normalize=0,loudnorm=I={MASTER_LUFS}:TP=-1.0:LRA=11[a]')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VID, '-i', VOICE, '-i', CUE, '-filter_complex', fc,
                '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{vd:.3f}', OUT], check=True)
print('wrote', OUT, f'{vd:.1f} s, bed gain {gain:+.1f} dB, final {lufs(OUT):.1f} LUFS')
