# adds who-speaks-when to work/tl.json (needed by film.html for talking, captions and the speaker chip)
import json
vo = json.load(open('work/vo.json')); tl = json.load(open('work/tl.json'))
parts = [p for sc in vo for p in sc if 'wav' in p]
tl['spk'] = [[p['who'], t, p['dur']] for p, (w, t) in zip(parts, tl['place'])]
json.dump(tl, open('work/tl.json', 'w')); print(tl['spk'])
