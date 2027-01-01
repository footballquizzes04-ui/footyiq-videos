# Value charts (year -> number) from a spec JSON (env SPEC). See specs/example_values_boxingday.json.
import json,os
S=json.load(open(os.environ.get('SPEC','spec.json')))
GAMES=[]
for c in S['charts']:
    data=[(str(y),float(v)) for y,v in c['data']]
    ys=[int(y) for y,_ in data]; assert ys==sorted(ys) and len(set(ys))==len(ys), c['name']
    assert all(v>=0 for _,v in data) or 'ymin' in c, c['name']+": negative values need ymin"
    for k in c.get('notes',{}): assert int(k) in ys, f"note year {k} not in {c['name']}"
    GAMES.append(dict(name=c['name'].upper(),col=tuple(c['col']),sub=c['sub'],unit=c.get('unit',''),under=c.get('under',''),
        grid=c['grid'],data=data,years=ys,notes={str(k):v for k,v in c.get('notes',{}).items()},ymin=c.get('ymin',0),
        flash=c.get('flash','min'),decimals=c.get('decimals',0)))
assert len(GAMES)==3
