from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,hashlib
base=Path('output/lsynth-semantic-study').resolve();lib=base/'preview-library'
keys=['BRICK_ARC','FIBER_OPTICS_CABLE','FIBER_OPTICS_CABLE_WIDE','HOSE_FLEXIBLE_12L','HOSE_FLEXIBLE_19L','TECHNIC_AXLE_FLEXIBLE','TECHNIC_CHAIN_TREAD_38','TECHNIC_FLEX-SYSTEM','TECHNIC_PNEUMATIC_HOSE','TECHNIC_TREAD','TECHNIC_TREAD_CRAWLER','STRING_HOSE']
def one(key):
 p=next(Path('lsynth-examples').glob(key+'-Synthesis.*')); dest=base/'opaque-sources'/p.name;dest.parent.mkdir(exist_ok=True)
 lines=[];changed=0
 for line in p.read_text().splitlines():
  f=line.split(None,14)
  if len(f)==15 and f[:2]==['1','47']:
   f[1]='71';line=' '.join(f);changed+=1
  lines.append(line)
 dest.write_text('\n'.join(lines)+'\n')
 img=base/'previews'/key/'opaque-home.png'
 r=subprocess.run(['leocad','-l',str(lib),'-i',str(img),'-w','1400','-h','1000','--aa-samples','4','--shading','full','--line-width','1','--no-highlight','--no-fade-steps','--viewpoint','home',str(dest)],capture_output=True,text=True,timeout=90)
 print(key,r.returncode,flush=True)
 return dict(source=str(p),preview=str(img),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),change='Direct placement colour 47 -> 71 only; no geometry changes',placements_recoloured=changed,ok=img.exists() and r.returncode==0)
with ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(one,keys))
(base/'opaque-renders.json').write_text(json.dumps(rows,indent=2))
