"""Run with Python 3.9+ from any directory. No network or external packages."""
import json
from pathlib import Path
from datetime import time
root = Path(__file__).resolve().parent
data = json.loads((root/'manifest.json').read_text(encoding='utf8'))
ids = set(data['group']['members'])
assert ids == {'tomori','anon','rana','soyo','taki'}
assert len(data['bots']) == len(data['group']['members']) == len(ids)
assert {b['id'] for b in data['bots']} == ids
for file in data['shared'] + ['AGENT.md','README.md','TESTS.md','SOURCES.md']:
    assert (root/file).stat().st_size
groups = ['Sat','Sun']
dms, keys = [], set()
for b in data['bots']:
    assert set(b['calls']) == ids - {b['id']}
    assert b['description'] in (root/b['persona']).read_text(encoding='utf8')
    r = b['routine']
    assert (root/r['prompt']).is_file()
    assert time(9) <= time.fromisoformat(r['local_time']) < time(23)
    keys.add(r['key'])
    groups.append(r['group_days'])
    assert 'dm_day' not in r and r['dm_frequency'] == 'daily'
    assert r['dm_daily_limit'] == 1
    dm = time.fromisoformat(r['dm_local_time'])
    assert time(9) <= dm < time(23) and dm != time.fromisoformat(r['local_time'])
    dms.append(dm)
assert len(keys) == len(set(dms)) == 5
assert set(groups) == set('Mon Tue Wed Thu Fri Sat Sun'.split())
print('OK: 5 profiles, 20 directed names, 7 group slots, 5 daily DM slots')
event = data['events']
assert event['key'] not in keys and (root/event['prompt']).is_file()
assert event['times'] == ['09:15','15:15']
assert max(event['times']) < min(b['routine']['local_time'] for b in data['bots'])
print('OK: event routine precedes ordinary group slots')
for bot in data['bots']:
    assert bot['avatar'] == f"avatars/{bot['id']}.webp"
    raw = (root/bot['avatar']).read_bytes()
    assert raw[:4] == b'RIFF' and raw[8:12] == b'WEBP'
    assert int.from_bytes(raw[4:8], 'little') + 8 == len(raw)
    assert bot['avatar'] in (root/'README.md').read_text(encoding='utf8')
print('OK: 5 WebP avatars and README references')
for b in data['bots']:
    card = (root/b['persona']).read_text(encoding='utf8')
    assert card.startswith('# ' + b['name'] + '\n')
    links = card.split('## 会把话交给谁')[1].split('## 手机另一边')[0]
    assert links.count('\n- ') == 4
    for nickname in b['calls'].values():
        assert nickname.split('／')[0] in links
print('OK: all directed relationships covered')
