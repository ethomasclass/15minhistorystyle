"""The two narrated subscribe reminders (edit/BRAND_BEATS.md), voiced the way tools/vo_patch.py voices a patch line.

  mid   appended to ch06_the_heist as a new last paragraph (after "a stack of paper.")
  end   a clip of its own for the end screen: public/audio/end_thanks.wav + end_thanks.words.json (clip-relative times)

  python tools/vo_subscribe.py [mid] [end]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vo_patch as P  # noqa: E402  (sets Ep 1's voice settings before voice.py is read)
V = P.V

MID = "Quick favor: hit subscribe. It's free, and unlike that treaty, it doesn't need two-thirds of the Senate."
END = "Thanks for watching. If you want more stories like this one, subscribe, and I'll see you next time."

if __name__ == '__main__':
    V.env()
    want = set(sys.argv[1:]) or {'mid', 'end'}
    if 'mid' in want:
        P.patch('ch06_the_heist', 'append', None, MID)
    if 'end' in want:
        paras = [p for p in open(os.path.join(P.SCRIPT, 'ch09_back_to_the_question.txt'), encoding='utf-8').read().split('\n\n') if p.strip()]
        clip, words, plain = P.voice_line(END, paras[-1], '')
        P.write_wav(os.path.join(P.AUD, 'end_thanks.wav'), clip)
        json.dump({'text': plain, 'duration': round(len(clip) / V.RATE, 3), 'words': words},
                  open(os.path.join(P.AUD, 'end_thanks.words.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
        print(f'end_thanks: {len(clip) / V.RATE:.2f}s', [(w['w'], w['s']) for w in words])
