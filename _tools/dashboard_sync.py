#!/usr/bin/env python3
"""KodeX dashboard sync.

  KX_PW=<password> python3 sync.py merge FACTS.json   # run from the repo root
  KX_PW=<password> python3 sync.py encrypt DATA.json  # bootstrap

Reads _specs/*.json, merges mailbox facts into the previous encrypted state
(dashboard/data.enc.json) and writes the new encrypted state.
"""
import os, sys, json, glob, base64, subprocess
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

OUT = 'dashboard/data.enc.json'
PAGES = 'https://huzaifali24.github.io/kodex_previews/'
IT = 250000


def key(salt):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=IT).derive(os.environ['KX_PW'].encode())


def enc(data):
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(key(salt)).encrypt(iv, json.dumps(data, ensure_ascii=False).replace('<', '\\u003c').encode(), None)
    e = lambda x: base64.b64encode(x).decode()
    json.dump(dict(salt=e(salt), iv=e(iv), it=IT, ct=e(ct)), open(OUT, 'w'))


def dec():
    P = json.load(open(OUT))
    d = lambda x: base64.b64decode(x)
    k = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=d(P['salt']), iterations=P['it']).derive(os.environ['KX_PW'].encode())
    return json.loads(AESGCM(k).decrypt(d(P['iv']), d(P['ct']), None))


def built_time(slug):
    try:
        r = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%cI', '-1', '--', f'_specs/{slug}.json'], capture_output=True, text=True)
        s = r.stdout.strip()
        if s:
            from datetime import datetime, timezone
            return datetime.fromisoformat(s).astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    except Exception:
        pass
    return ''


def merge(facts):
    prev = dec() if os.path.exists(OUT) else dict(leads=[], camps=[])
    leads = {l['email'].lower(): l for l in prev['leads'] if l.get('email')}
    summaries = sorted(facts.get('summaries', []), key=lambda s: s['uid'])
    sends = sorted(facts.get('sends', []), key=lambda s: s['date'])
    for f in glob.glob('_specs/*.json'):
        try:
            sp = json.load(open(f))
        except Exception:
            continue
        em = (sp.get('email') or '').lower()
        if not em:
            continue
        slug = sp.get('slug') or os.path.basename(f)[:-5]
        l = leads.get(em) or dict(email=em, region='', sent='', status='waiting', note='', statusAt='', fu=[], built=built_time(slug))
        l.update(slug=slug, name=sp.get('business_name') or l.get('name', ''), city=sp.get('city', l.get('city', '')), niche=sp.get('niche', l.get('niche', '')),
                 lang=sp.get('lang', l.get('lang', '')), phone=sp.get('phone', l.get('phone', '')), addr=sp.get('address', l.get('address', l.get('addr', ''))),
                 anchor=sp.get('anchor', l.get('anchor', '')), url=f'{PAGES}{slug}/', shot=f'{PAGES}{slug}/preview.jpg')
        l.setdefault('fu', [])
        leads[em] = l
    for s in sends:
        l = leads.get(s['to'].lower())
        if not l:
            continue
        kind = s.get('kind')
        if not l['sent'] and kind != 'reply':
            l['sent'] = s['date']
            l['_uid'] = s['uid']
        elif kind == 'followup' or (kind is None and l['sent'] and s['date'] > l['sent']):
            if not any(abs(_t(x) - _t(s['date'])) < 120 for x in l['fu']) and s['date'] != l['sent']:
                l['fu'].append(s['date'])
    for l in leads.values():
        if not l.get('region') and l.get('_uid'):
            nxt = [m for m in summaries if m['uid'] > l['_uid']]
            if nxt:
                l['region'] = nxt[0]['region']
        if not l.get('region'):
            l['region'] = 'Unassigned'
    for r in facts.get('replies', []):
        l = leads.get(r['email'].lower())
        if l and r.get('status') in ('declined', 'auto', 'interested', 'bounced', 'won'):
            l['status'], l['note'], l['statusAt'] = r['status'], r.get('note', ''), r.get('at', '')
    for l in leads.values():
        l['removed'] = not os.path.isdir(l['slug']) if l.get('slug') else l.get('removed', False)
        l.pop('_uid', None)
    prevc = {c['region']: c for c in prev.get('camps', [])}
    camps = []
    for c in facts.get('camps', []):
        p = prevc.get(c['region'], {})
        camps.append(dict(region=c['region'], day=c.get('day', p.get('day', 0)), last=c.get('last', 'ok'), note=c.get('note', ''), next=c.get('next', ''),
                          local=c.get('local') or p.get('local', ''), pkt=p.get('pkt', '')))
    order = ['US', 'UK', 'Italy', 'Switzerland', 'Canada', 'Australia', 'Ireland', 'Netherlands', 'France', 'Finland']
    camps.sort(key=lambda c: order.index(c['region']) if c['region'] in order else 99)
    out = dict(asof=facts['asof'], leads=sorted(leads.values(), key=lambda l: l.get('sent') or ''), camps=camps or prev.get('camps', []))
    enc(out)
    print('leads', len(out['leads']), 'camps', len(out['camps']), 'unassigned', sum(1 for l in out['leads'] if l['region'] == 'Unassigned'))


def _t(iso):
    from datetime import datetime
    return datetime.fromisoformat(iso.replace('Z', '+00:00')).timestamp()


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'encrypt':
        enc(json.load(open(sys.argv[2])))
    elif cmd == 'merge':
        merge(json.load(open(sys.argv[2])))
    elif cmd == 'decrypt':
        json.dump(dec(), open(sys.argv[2], 'w'), indent=1)
