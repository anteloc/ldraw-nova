from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,logging,subprocess,sys
from ldraw import Piece,parse_model_result
from ldraw_tools.common import get_parts,library_path
from lsynth_nova.cli import PARTS_DIR

logging.disable(logging.WARNING)
BASE=Path('output/lsynth-semantic-study').resolve()
LIB=library_path(); MINI=BASE/'preview-library'; (MINI/'parts').mkdir(parents=True,exist_ok=True);(MINI/'p').mkdir(exist_ok=True)
parts=get_parts();bundled={p.name.lower():p for p in PARTS_DIR.glob('*.dat')};seen=set();missing=set();index={}
for name in ['LDConfig.ldr','LDConfig.ldr'.lower()]:
 if (LIB/name).exists():
  d=MINI/'LDConfig.ldr'
  if not d.exists():d.symlink_to(LIB/name)
  break

def include(ref):
 key=ref.lower().replace('\\','/')
 if key in seen:return
 seen.add(key)
 if key in bundled:
  p=bundled[key];dest=MINI/'parts'/key
  raw=p.read_bytes()
  try:body=raw.decode('utf-8')
  except UnicodeDecodeError:body=raw.decode('latin-1')
  dest.write_text(body)
  model=parse_model_result(body,name=p.name).model
  objects=model.objects; index[key]=model.description or key
 else:
  part=parts.find_part(code=key.removesuffix('.dat'))
  if part is None:missing.add(key);return
  p=part.path.resolve(); dest=MINI/p.relative_to(LIB)
  dest.parent.mkdir(parents=True,exist_ok=True)
  if not dest.exists():dest.symlink_to(p)
  objects=part.objects
  if dest.parent==MINI/'parts':index[dest.name]=part.description
 for obj in objects:
  if isinstance(obj,Piece):include(obj.reference)

sources=sorted(Path('lsynth-examples').glob('*-Synthesis.*'))
models={}; refs={}
for p in sources:
 m=parse_model_result(p.read_text(encoding='utf-8-sig'),name=p.name).model
 models[p]=m;refs[p]={s.reference.lower() for s in m.pieces}
 for ref in refs[p]:include(ref)
(MINI/'parts.lst').write_text('\n'.join(f'{name} {desc}' for name,desc in sorted(index.items()))+'\n')
print('Library prepared; missing:',sorted(missing),flush=True)

def render(p):
 name=p.stem.split('-Synthesis')[0];folder=BASE/'previews'/name;folder.mkdir(parents=True,exist_ok=True)
 row=dict(file=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),missing_direct=sorted(refs[p]&missing),views={})
 for view in ['home','front']:
  target=folder/f'{view}.png'
  command=['leocad','-l',str(MINI),'-i',str(target),'-w','1200','-h','900','--aa-samples','4','--shading','full','--line-width','1','--no-highlight','--no-fade-steps','--viewpoint',view,str(p.resolve())]
  try:
   r=subprocess.run(command,capture_output=True,text=True,timeout=90)
   row['views'][view]=dict(ok=r.returncode==0 and target.exists(),log=(r.stdout+r.stderr)[-2500:],file=str(target))
  except Exception as e:row['views'][view]=dict(ok=False,error=str(e))
 print(name, [v['ok'] for v in row['views'].values()],flush=True)
 return row
with ThreadPoolExecutor(max_workers=2) as pool: rows=list(pool.map(render,sources))
(BASE/'renders.json').write_text(json.dumps(dict(missing_dependencies=sorted(missing),models=rows),indent=2))
