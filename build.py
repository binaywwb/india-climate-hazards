"""Run python build.py with the two release files under data/."""
from pathlib import Path
import json,csv,re,math
base=Path(__file__).resolve().parent
src=base/'data'
def project(pair):
    lon,lat=pair[:2]
    return (round((lon-67)*925), round((38-lat)*1000))
def draw(geom):
    polygons=geom['coordinates']
    if geom['type']=='Polygon': polygons=[polygons]
    return ''.join('M'+' '.join('%d,%d'%project(pt) for pt in ring)+'Z' for poly in polygons for ring in poly)
G={}
for f in json.loads((src/'india_districts_2020.geojson').read_text(encoding='utf-8'))['features']:
    p=f['properties']
    key=int(p['JID'])
    assert key not in G
    G[key]=[p['state'],p['district'],draw(f['geometry'])]
def num(s):
    return float(s) if s else None
E=[]
with (src/'india_climate_events.csv').open(encoding='utf-8-sig',newline='') as file:
    for r in csv.DictReader(file):
        ids=json.loads(r['district_ids'])
        assert set(ids)<=G.keys() and re.fullmatch('[0-9-]+IND',r['event'])
        assert 2000<=int(r['Start Year'])<=int(r['End Year'])<=2026
        E.append(dict(id=r['event'],type=r['Disaster Type'],sub=r['Disaster Subtype'],name=r['Event Name'] or None,
            y=int(r['Start Year']),z=int(r['End Year']),a=r['start_date'] or None,b=r['end_date'] or None,
            days=num(r['duration_days']),deaths=num(r['India_deaths']),affected=num(r['India_total_affected']),
            loss=num(r['India_damage_USD']),ids=ids,states=json.loads(r['state_names']),
            m=num(r['Start Month']),n=num(r['End Month']),loc=r['Location'] or None))
assert len(G)==735 and len(E)==len({e['id'] for e in E}) and E
E.sort(key=lambda e:(e['y'],e['m'] or 0,e['a'] or ''),reverse=True)
payload=json.dumps(dict(W=29000,H=31500,G=G,E=E),allow_nan=False,separators=(',',':')).replace('<',r'\u003c')
template=(base/'atlas.template.html').read_text(encoding='utf-8')
assert template.count('ATLAS_PAYLOAD')==1
html=template.replace('ATLAS_PAYLOAD',payload)
(base/'dist').mkdir(exist_ok=True)
(base/'dist/index.html').write_text(html,encoding='utf-8')
print(len(G),'districts',len(E),'events',sum(len(e['ids']) for e in E),'district links')
