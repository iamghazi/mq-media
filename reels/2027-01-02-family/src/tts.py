# Kokoro v1.0 (onnx) voice for each spoken line, with word timings from the model's token durations.
# usage: python3 tts.py VOICE SPEED   -> work/vo/*.wav, work/vo.json
import json, re, sys, os, wave
import numpy as np, onnxruntime as ort

M = os.environ.get('KOKORO_DIR', '/tmp/kokoro-multi-lang-v1_0')
VOICE = sys.argv[1] if len(sys.argv) > 1 else 'am_michael'
SPEED = float(sys.argv[2]) if len(sys.argv) > 2 else 1.12
SR = 24000

tok = {}
for line in open(os.path.join(M, 'tokens.txt'), encoding='utf-8'):
    line = line.rstrip('\n')
    if not line: continue
    sym, i = line[:line.rfind(' ')], int(line[line.rfind(' ') + 1:])
    tok[sym if sym else ' '] = i
LEX = {}
for line in open(os.path.join(M, 'lexicon-us-en.txt'), encoding='utf-8'):
    p = line.rstrip('\n').split(' ')
    if p[0] not in LEX: LEX[p[0]] = ''.join(p[1:])
CUSTOM = {
    'pythagoras': 'pəθˈæɡəɹəs', "can't": 'kˈænt', 'unsee': 'ʌnsˈi', 'maths': 'mˈæθs', 'bmi': 'bˌiˌɛmˈI', 'existed': 'ɪɡzˈɪstɪd', '3200': 'θˈɜɹɾi tˈu hˈʌndɹəd', '148': 'ɐ hˈʌndɹəd ænd fˈɔɹɾi ˈAt', 'iit': 'ˌIˌIˈti', 'whatsapp': 'wˈʌtsˌæp', 'dirham': 'dˈɪɹhʌm', 'dirhams': 'dˈɪɹhʌmz', 'dsf': 'dˌiˌɛsˈɛf', 'karak': 'kˈʌɹʌk', 
}

def _lx(ws): return ''.join(LEX[w] for w in ws.split())
CUSTOM.update({'burj':'bˈʊɹʤ','khalifa':'kəlˈifə','khalifas':'kəlˈifəz','eiffel':'ˈIfəl','kilometres':'kɪlˈɑməɾəɹz',
 '828':_lx('eight hundred and twenty eight'),'10000':_lx('ten thousand'),'80th':_lx('eightieth'),'150th':_lx('one hundred and fiftieth'),
 '124':_lx('a hundred and twenty four'),'555':_lx('five hundred and fifty five'),'hatta':'hˈæɾə'})
CUSTOM.update({'multiplies':'mˈʌltəplˌIz'})
CUSTOM.update({'1970':_lx('nineteen seventy'),'tvs':'tˌiˈviz'})
CUSTOM.update({'nol':'nˈOl','2009':_lx('two thousand and nine'),'9th':_lx('ninth'),'opened':LEX['open']+'d'})
CUSTOM.update({'2500':_lx('two thousand five hundred'),"sun's":LEX['sun']+'z','divides':LEX['divide']+'z'})
CUSTOM.update({'6670':_lx('six thousand six hundred and seventy'),'2012':_lx('twenty twelve')})
CUSTOM.update({'1024':_lx('one thousand and twenty four'),'839':_lx('eight hundred and thirty nine'),'440000':_lx('four hundred and forty thousand'),
 '380000':_lx('three hundred and eighty thousand'),'220000':_lx('two hundred and twenty thousand'),'2002':_lx('two thousand and two'),
 'millimetres':LEX['millimeters'] if 'millimeters' in LEX else 'mˈɪləmˌiɾəɹz','centimetres':LEX['centimeters'] if 'centimeters' in LEX else 'sˈɛntəmˌiɾəɹz',
 'metres':LEX['meters'],'gallivan':'ɡˈæləvən','britney':LEX.get('britney','bɹˈɪtni'),'doubling':LEX.get('doubling','dˈʌbəlɪŋ')})
CUSTOM.update({'720':_lx('seven hundred and twenty'),'265':_lx('two hundred and sixty five'),'455':_lx('four hundred and fifty five'),'redraw':'ɹidɹˈɔ','ali':'ˈɑli','santa':'sˈæntə'})
CUSTOM.update({'omar':'ˈOmɑɹ','sara':'sˈɑɹə'})
CUSTOM.update({'luqaimat':'lʊkˈImɑt'})
CUSTOM.update({'1995':_lx('nineteen ninety five'),'1000':_lx('one thousand'),'11574':_lx('eleven thousand five hundred and seventy four'),'31700':_lx('thirty one thousand seven hundred'),'365':_lx('three hundred and sixty five')})
CUSTOM.update({'lina':'lˈinə','zaid':'zˈAd'})
CUSTOM.update({'bluebook':LEX['blue']+LEX['book'],'uae':'jˌuˌAˈi'})
CUSTOM.update({'343':_lx('three hundred and forty three'),'1029':_lx('one thousand and twenty nine'),'300000':_lx('three hundred thousand'),'kilometre':LEX['kilometer'] if 'kilometer' in LEX else 'kɪlˈɑməɾəɹ'})
CUSTOM.update({k:_lx(v) for k,v in {'347':'three hundred forty seven','653':'six hundred fifty three','652':'six hundred fifty two','999':'nine hundred ninety nine','580':'five hundred eighty','420':'four hundred twenty','582':'five hundred eighty two','264':'two hundred sixty four'}.items()})
CUSTOM.update({'zara':'zˈɑɹə','rayan':'ɹˈIən','720':_lx('seven twenty'),'801':_lx('eight oh one'),'745':_lx('seven forty five'),'736':_lx('seven thirty six'),'815':_lx('eight fifteen'),'645':_lx('six forty five'),'945':_lx('nine forty five')})
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + n2w(n % 100))
    return str(n)
def num_words(w):
    m = re.fullmatch(r'(\d+)(?:\.(\d+))?', w)
    if not m: return None
    n = int(m.group(1))
    s = (ONES[n // 100] + ' ' + n2w(n % 100)) if 100 <= n < 1000 and n % 100 >= 10 else n2w(n)
    if m.group(2): s += ' point ' + ' '.join(ONES[int(d)] for d in m.group(2))
    return s

def word_ph(w):
    core = re.sub(r"[^a-z0-9'.\-]", '', w.lower()).strip('.').replace('’', "'")
    if core in CUSTOM: return CUSTOM[core]
    if core in LEX: return LEX[core]
    nw = num_words(core)
    if nw: return ' '.join(word_ph(x) for x in nw.split()).replace(' ', '')
    if '-' in core: return ''.join(word_ph(x) for x in core.split('-'))
    if core.endswith("'s") and core[:-2] in LEX: return LEX[core[:-2]] + 'z'
    if core.endswith('s') and core[:-1] in LEX: return LEX[core[:-1]] + 'z'
    raise KeyError(core)

sess = ort.InferenceSession(os.path.join(M, 'model.onnx'))
meta = sess.get_modelmeta().custom_metadata_map
spk = dict(x.split('->') for x in meta['speaker2id'].split(','))[VOICE]
voices = np.fromfile(os.path.join(M, 'voices.bin'), dtype=np.float32).reshape(-1, 510, 256)

def synth(text):
    words = text.split()
    ids, spans = [0], []
    for k, w in enumerate(words):
        ph = word_ph(w)
        a = len(ids)
        ids += [tok[c] for c in ph if c in tok]
        b = len(ids)
        pm = re.search(r'([.,?!:;])$', w)
        if pm: ids.append(tok[{':': ',', ';': ','}.get(pm.group(1), pm.group(1))])
        spans.append((a, b))
        if k < len(words) - 1: ids.append(tok[' '])
    ids.append(0)
    style = voices[int(spk), min(len(ids) - 2, 509)][None, :]
    audio, dur = sess.run(None, {'tokens': np.array([ids], dtype=np.int64), 'style': style, 'speed': np.array([SPEED], dtype=np.float32)})
    audio = audio.astype(np.float32).reshape(-1); dur = np.asarray(dur).reshape(-1).astype(np.float64)
    spf = len(audio) / dur.sum()                      # samples per duration unit
    cum = np.concatenate([[0], np.cumsum(dur)])
    wt = [round(cum[a] * spf / SR, 3) for a, b in spans]
    return audio, wt, words

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from timeline import SCENES
    os.makedirs('work/vo', exist_ok=True)
    out = []
    miss = set()
    for parts in SCENES:
        for p in parts:
            if isinstance(p, str):
                for w in p.split():
                    try: word_ph(w)
                    except KeyError as e: miss.add(str(e))
    if miss: print('MISSING', sorted(miss)); sys.exit(1)
    for si, parts in enumerate(SCENES, 1):
        sc = []
        for pi, p in enumerate(parts):
            if not isinstance(p, str): sc.append({'gap': p}); continue
            a, wt, words = synth(p)
            # trim leading / trailing silence a little, keep timings aligned
            thr = 0.01 * np.abs(a).max(); nz = np.where(np.abs(a) > thr)[0]
            s0 = max(0, nz[0] - int(0.03 * SR)); s1 = min(len(a), nz[-1] + int(0.08 * SR))
            a = a[s0:s1]; wt = [max(0.0, round(t - s0 / SR, 3)) for t in wt]
            fn = f'work/vo/s{si}_{pi}.wav'
            with wave.open(fn, 'wb') as f:
                f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
                f.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
            sc.append({'wav': fn, 'dur': round(len(a) / SR, 3), 'words': words, 'w': wt})
            print(fn, round(len(a) / SR, 2))
        out.append(sc)
    json.dump(out, open('work/vo.json', 'w'))
