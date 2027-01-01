# Builds the chart data from a spec JSON (path in env SPEC). See specs/example.json and RUNBOOK.md.
import json,os
S=json.load(open(os.environ.get('SPEC','spec.json')))
# Tiers 1-5 are national. Tier 6 depends on region. Tiers 7+ come from the spec ("low_tiers": [["Isthmian Premier",22], ...]).
REG=S.get('region','south')  # 'north' or 'south'
TOP=[("Premier League",20),("Championship",24),("League One",24),("League Two",24),("National League",24),
     ("NL North" if REG=='north' else "NL South",22)]
low=[tuple(x) for x in S.get('low_tiers',[])]
maxt=max(r[1] for c in S['clubs'] for r in c['rows'])
TIERS=(TOP+low)[:max(min(maxt+1,len(TOP+low)),5)]  # one spare tier under the lowest club looks better
assert len(TIERS)>=maxt, "low_tiers must name every tier below 6 that a club played in"
OFF=[0];[OFF.append(OFF[-1]+s) for _,s in TIERS]
R=sum(s for _,s in TIERS)
def Y(a): return f"{a}–{str(a+1)[2:]}"
def nm(y,t):
    if t==1: return "Premier League" if y>=1992 else "First Division"
    if t==2: return "Championship" if y>=2004 else ("First Division" if y>=1992 else "Second Division")
    if t==3: return "League One" if y>=2004 else ("Second Division" if y>=1992 else "Third Division")
    if t==4: return "League Two" if y>=2004 else ("Third Division" if y>=1992 else "Fourth Division")
    if t==5: return "Conference" if y<2015 else "National League"
    if t==6: return ("Conference " if y<2015 else "National League ")+("North" if REG=='north' else "South")
    return S['low_tiers'][t-7][0]
def build(rows):
    rows=[tuple(r) for r in rows]
    for y,t,p in rows: assert 1<=t<=len(TIERS) and p>=1, (y,t,p)
    return dict(data=[(Y(y),R+1-(OFF[t-1]+min(p,TIERS[t-1][1]))) for y,t,p in rows],pos=[p for _,_,p in rows],
                tiern=[f"{nm(y,t)} (tier {t})" for y,t,p in rows],ntiers=len(TIERS),R=R)
GAMES=[]
for c in S['clubs']:
    rows=c['rows']; ys=[r[0] for r in rows]
    assert ys==sorted(ys) and len(set(ys))==len(ys), c['name']+": seasons out of order or repeated"
    GAMES.append(dict(name=c['name'].upper(),col=tuple(c['col']),sub="position in the English league ladder",
                      notes={Y(int(k)):v for k,v in c.get('notes',{}).items()},**build(rows)))
    for k in c.get('notes',{}): assert int(k) in ys, f"note year {k} not in {c['name']} seasons"
assert len(GAMES) in (2,3)
