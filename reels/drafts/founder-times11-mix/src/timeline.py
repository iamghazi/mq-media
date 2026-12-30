import json, re
# speech spans from silencedetect (-38 dB, 0.18 s) on the HeyGen audio
SEG = [
 (1.14, 3.64, "Hi, I am Himanshu from Math Quotient in Dubai."),
 (4.15, 6.05, "Here is a trick your child can use today."),
 (6.53, 8.54, "To multiply a two-digit number by 11,"),
 (9.07, 10.06, "add its two digits,"),
 (10.44, 11.49, "and put the sum in the middle."),
 (11.92, 12.14, "Look:"),
 (12.69, 13.77, "52 times 11."),
 (14.22, 15.62, "5 plus 2 is 7."),
 (15.99, 16.93, "Put the 7 in the middle."),
 (17.34, 19.00, "The answer is 572."),
 (19.61, 20.20, "Now you try:"),
 (20.56, 21.80, "63 times 11."),
 (22.36, 23.60, "Write your answer in the comments."),
]
SAY = {'52': 'fifty two', '11': 'eleven', '5': 'five', '2': 'two', '7': 'seven', '572': 'five hundred seventy two', '63': 'sixty three'}
def syl(w):
    k = re.sub(r'[^a-z0-9]', '', w.lower())
    s = SAY.get(k, k)
    return max(1, len(re.findall(r'[aeiouy]+', s)))
words, wt, seg = [], [], []
for si, (a, b, txt) in enumerate(SEG):
    ws = txt.split(); n = [syl(w) for w in ws]; tot = sum(n); t = a
    for w, k in zip(ws, n):
        words.append(w); wt.append(round(t, 3)); seg.append(si); t += (b - a) * k / tot
# shots: H = full talking head, A = animation with the founder in a small circle
SHOTS = [
 ['H', 0.00, 3.95, {'zoom': [1.0, 1.06]}],
 ['H', 3.95, 6.32, {'zoom': [1.2, 1.24]}],
 ['A', 6.32, 11.72, {'scene': 'rule'}],
 ['H', 11.72, 12.62, {'zoom': [1.22, 1.24]}],
 ['A', 12.62, 19.32, {'scene': 'ex'}],
 ['H', 19.32, 22.10, {'zoom': [1.04, 1.1]}],
 ['A', 22.10, 24.64, {'scene': 'turn'}],
]
json.dump({'total': 24.64, 'words': words, 'w': wt, 'seg': seg, 'segs': [[a, b] for a, b, _ in SEG], 'shots': SHOTS}, open('work/tl.json', 'w'))
print(len(words), 'words')
