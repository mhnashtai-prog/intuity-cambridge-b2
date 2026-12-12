#!/usr/bin/env python3
"""Write the Good (Band 4) and Excellent (Band 5) emails and stories into their samples files.

11 Dec 2026 (the owner, after the essays: "excellent idea", and the samples "have to be faithful to the model
cards"). Pass is each text's Guided answer, as it stands, kept clean. Good and Excellent are written by hand in
tools/email-bands.py and tools/story-bands.py; this script checks each one before it lands, and lands nothing if
any check fails (unless --force):

Emails (skills/writing/emails/data/email-samples.json, keys good and excellent beside guided):
  - every greeting, signpost, view and card phrase ([g:] [d:] [o:] [f:]) is on the email model cards
    (emails-cards-models.json): the register's shared pools and the email's own type;
  - as many paragraphs as the Pass answer (each takes its block's label), 140 to 190 words.
Stories (skills/writing/narrative/data/narrative-samples.json, good and excellent beside guided):
  - every ingredient ([i:]) is on the story model cards (narrative-cards-models.json), he/she/they for the card's I;
  - Good uses B2 core ingredients only (grade 2); Excellent adds two or three ambitious ones (grade 3), as the
    cards' own note says ("worth one or two per story, costly if overused"), and nothing plain (grade 1);
  - four paragraphs (Scene, Develop, Tension, Resolution), the given first sentence first, the two things the
    task asks for, 140 to 190 words; each paragraph's craft note is written from its ingredients.
Then run tools/build-samples-gallery.py. Never edit these keys by hand.
"""
import importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'skills', 'writing')
FORCE = '--force' in sys.argv


def mod(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'tools', name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.B


def norm(s):
    s = s.replace('…', '...').lower()
    s = re.sub(r'\s+', ' ', s).strip()
    return s.strip(' .,!?:;—-').strip()


def words(s):
    return len(re.sub(r'\[[a-z]:([^\]]+)\]', r'\1', s).split())


BAD = re.compile(r'research shows|statistics show|has been proven|studies show', re.I)
errs = []

# ---------------------------------------------------------------- emails
EB = mod('email-bands')
ec = json.load(open(os.path.join(W, 'emails', 'data', 'emails-cards-models.json'), encoding='utf-8'))
ETYPE = {'job_application': 'Application', 'requesting_information': 'Request', 'complaining': 'Complaint',
         'reacting_to_news': 'Congratulate', 'reacting_and_inviting': 'Invite', 'apology_informal': 'Apologise',
         'giving_advice': 'Advise', 'arrangements_informal': 'Arrange'}


def txt(x):
    return x['t'] if isinstance(x, dict) else x


def epool(reg, typ):
    R = ec['registers'][reg]; sh = R['shared']; ty = R['types'][typ]
    items = list(sh['signoff']) + [txt(x) for v in sh['signpostFeature'].values() for x in v] + list(sh['view'])
    items += [txt(x) for v in ty.get('signpostFeature', {}).values() for x in v]
    for sec in ('open', 'argue', 'close'):
        for v in ty[sec].values(): items += [txt(x) for x in v]
    out = set()
    for it in items:
        for seg in re.split(r'\.\.\.|…', it):
            if norm(seg): out.add(norm(seg))
    greet = [re.compile('^' + re.escape(norm(g)).replace(r'\[name\]', r'[^,]+').replace(r'\[company\]', r'[^,]+')
                        .replace(r'\[name/team\]', r'[^,]+') + '$') for g in sh['greeting']]
    return out, greet


def sentences(p):
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z\'"«])', p) if s.strip()]


def marked(p, keep='gdof'):
    """«» on the card phrases, as the Pass answer's key expressions; support moves stay plain."""
    return re.sub(r'\[([a-z]):([^\]]+)\]', lambda m: ('«%s»' % m.group(2)) if m.group(1) in keep else m.group(2), p)


ep = os.path.join(W, 'emails', 'data', 'email-samples.json')
edata = json.load(open(ep, encoding='utf-8'))
for reg in ('formal', 'informal'):
    for i, s in edata[reg].items():
        key = reg + '-' + i
        b = EB.get(key)
        if not b:
            errs.append('%s: not written yet' % key); continue
        P, G = epool(reg, ETYPE[s['taskType']])
        for band in ('good', 'excellent'):
            paras = b[band]; t = ' '.join(paras)
            if len(paras) != len(s['guided']): errs.append('%s %s: %d paragraphs, Pass has %d' % (key, band, len(paras), len(s['guided'])))
            n = words(t)
            if not 140 <= n <= 190: errs.append('%s %s: %d words' % (key, band, n))
            for k, ph in re.findall(r'\[([gdof]):([^\]]+)\]', t):
                ok = any(g.match(norm(ph)) for g in G) if k == 'g' else norm(ph) in P
                if not ok: errs.append('%s %s: not on the cards: [%s:%s]' % (key, band, k, ph))
            if BAD.search(t): errs.append('%s %s: invented evidence' % (key, band))
            # the closing block ends on the sign-off and the name: one block of sentences each, as the Pass answer
            s[band] = [{'label': g['label'], 'sentences': sentences(marked(p))} for g, p in zip(s['guided'], paras)]
            print('%-18s %-9s %3d words' % (key, band, n))

# ---------------------------------------------------------------- stories
SB = mod('story-bands')
nc = json.load(open(os.path.join(W, 'narrative', 'data', 'narrative-cards-models.json'), encoding='utf-8'))
PRON = r'\b(i|me|my|myself|he|him|his|himself|she|her|herself|they|them|their|themselves)\b'


def sn(s):
    s = norm(s.replace('…', ''))
    s = re.sub(PRON, 'P', s)
    return re.sub(r'\b(has|have)\b', 'H', s)


STAGES = list(nc['stages'].keys())     # scene, develop, tension, resolution
NAMES = {'Time / place': 'a time and place', 'Atmosphere adjectives': 'an atmosphere adjective',
         'Sensory details': 'a sensory detail', 'Weather & light': 'a detail of weather or light',
         'Time conjunctions': 'a time conjunction', 'Action verbs': 'an action verb', 'Speech verbs': 'a speech verb',
         "Show-don't-tell details": "a show-don't-tell detail", 'Reaction frames': 'a reaction',
         'Interrupters': 'an interrupter', 'Vivid verbs': 'a vivid verb', 'Intensifying adverbs': 'an intensifying adverb',
         'Physical reactions': 'a physical reaction', 'Closing time-markers': 'a closing time-marker',
         'Feeling words': 'a feeling word', 'Relief expressions': 'a note of relief', 'Reflections': 'a reflection'}
ING = {}   # normalised ingredient -> [(stage, class, grade)], the paragraph's own stage first when it looks one up
for st, S in nc['stages'].items():
    for cl, L in S['ingredients'].items():
        for x in L:
            k = sn(x['w'])
            if k: ING.setdefault(k, []).append((st, cl, x['grade']))
MUST = {'s_matt': (r'phone', r'friend'), 's_tom': (r'shark', r'photograph'), 's_jack': (r'black clouds', r'\bcave\b'),
        's_emma': (r'storm|rain|wind', r'surpris|secret'),
        # 12 Dec 2026: the six stories of tools/story-bank.py
        's_lucy': (r'driver', r'\bsong\b'), 's_ben': (r'\bcall|phoned|rang\b', r'injur|ankle'),
        's_sara': (r'noise', r'letter|envelope'), 's_dan': (r'\bmap\b', r'stranger|woman|\bman\b'),
        's_ana': (r'guitar', r'advice'), 's_leo': (r'\bkey\b', r'promise')}


def look(ph, stage):
    hits = ING.get(sn(ph))
    if not hits: return None
    return sorted(hits, key=lambda h: h[0] != stage)[0]


def note(stage, found):
    """The Pass answer's craft note, in the same voice: what each ingredient does, same kinds together,
    an ambitious one named as such."""
    lab = nc['stages'][stage]['label']
    groups = []
    for ph, cl, g in found:
        key = (cl, g == 3)
        hit = next((x for x in groups if x[0] == key), None)
        if hit: hit[1].append(ph)
        else: groups.append([key, [ph]])
    bits = []
    for (cl, amb), phs in groups:
        name = NAMES.get(cl, cl.lower())
        if amb: name = 'an ambitious ' + name.split(' ', 1)[1]
        elif len(phs) > 1: name = cl.lower().replace('&', 'and')
        bits.append('%s (%s)' % (name, ', '.join("'%s'" % p for p in phs)))
    body = ', '.join(bits[:-1]) + ' and ' + bits[-1] if len(bits) > 1 else (bits[0] if bits else '')
    return '%s (%s): %s.' % (stage.upper(), lab, body[0].upper() + body[1:] if body else '')


sp = os.path.join(W, 'narrative', 'data', 'narrative-samples.json')
sdata = json.load(open(sp, encoding='utf-8'))
for s in sdata['samples']:
    b = SB.get(s['id'])
    if not b:
        errs.append('%s: not written yet' % s['id']); continue
    for band in ('good', 'excellent'):
        paras = b[band]; t = ' '.join(paras); n = words(t)
        if len(paras) != 4: errs.append('%s %s: %d paragraphs' % (s['id'], band, len(paras)))
        if not 140 <= n <= 190: errs.append('%s %s: %d words' % (s['id'], band, n))
        if not paras[0].startswith(s['question']): errs.append('%s %s: does not begin with the given sentence' % (s['id'], band))
        plain = re.sub(r'\[i:([^\]]+)\]', r'\1', t)
        for rx in MUST[s['id']]:
            if not re.search(rx, plain, re.I): errs.append('%s %s: the task asks for %s' % (s['id'], band, rx))
        g3 = 0; out = []
        for st, p in zip(STAGES, paras):
            found = []
            for ph in re.findall(r'\[i:([^\]]+)\]', p):
                h = look(ph, st)
                if not h:
                    errs.append('%s %s: not on the cards: [i:%s]' % (s['id'], band, ph)); continue
                found.append((ph, h[1], h[2]))
                g3 += h[2] == 3
                if h[2] == 1: errs.append('%s %s: plain ingredient: %s' % (s['id'], band, ph))
                if band == 'good' and h[2] == 3: errs.append('%s good: ambitious ingredient: %s' % (s['id'], ph))
            out.append({'text': re.sub(r'\[i:([^\]]+)\]', r'«\1»', p), 'note': note(st, found)})
        if band == 'excellent' and not 2 <= g3 <= 3: errs.append('%s excellent: %d ambitious ingredients, not 2 or 3' % (s['id'], g3))
        if BAD.search(t): errs.append('%s %s: invented evidence' % (s['id'], band))
        s[band] = out
        print('%-18s %-9s %3d words  %d ambitious' % (s['id'], band, n, g3))

if errs:
    print('\n'.join(errs))
    if not FORCE:
        sys.exit('\n%d to fix; nothing written.' % len(errs))
with open(ep, 'w', encoding='utf-8') as f:
    f.write(json.dumps(edata, indent=1, ensure_ascii=False) + '\n')
with open(sp, 'w', encoding='utf-8') as f:
    f.write(json.dumps(sdata, indent=2, ensure_ascii=False) + '\n')
print('written: email-samples.json, narrative-samples.json')
