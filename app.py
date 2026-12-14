import csv, argparse, json, io, math
from pathlib import Path

def profile(stream):
    reader=csv.DictReader(stream);fields=reader.fieldnames or []
    out={k:{'missing':0,'numeric_count':0,'sum':0.0} for k in fields};rows=0
    for row in reader:
        rows+=1
        for k,s in out.items():
            v=(row.get(k) or '').strip()
            if not v:s['missing']+=1;continue
            try:n=float(v)
            except ValueError:continue
            if math.isfinite(n):s['numeric_count']+=1;s['sum']+=n
    for s in out.values():
        total=s.pop('sum');s['mean']=total/s['numeric_count'] if s['numeric_count'] else None
    return {'rows':rows,'columns':out}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('csv',nargs='?');a=p.parse_args()
    stream=Path(a.csv).open(newline='',encoding='utf8') if a.csv else io.StringIO('item,price\npen,10\nbook,30\npencil,\n')
    with stream:print(json.dumps(profile(stream),indent=2))
