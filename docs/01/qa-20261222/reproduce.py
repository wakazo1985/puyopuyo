"""From a checkout of this repository: python docs/01/qa-20261222/reproduce.py.
Runs only research fixture generators + static checks; never game or upstream suite."""
from pathlib import Path
import shutil,tempfile,subprocess,sys,hashlib
here=Path(__file__).resolve().parent
repo=here.parents[2]
src={
 'APPROVED_SCOPE_RULE_TRACE_20261218.md':'docs/01/APPROVED_SCOPE_RULE_TRACE_20261218.md',
 'feature-trace.json':'docs/01/design-20261218/feature-trace.json',
 'events.json':'docs/01/design-20261218/events.json',
 'layouts.json':'docs/01/design-20261218/layouts.json',
 'storage.json':'docs/01/design-20261218/storage.json',
 'CURRENT_ASSET_CATALOG_20261218.json':'docs/01/assets/CURRENT_ASSET_CATALOG_20261218.json',
 'EXECUTION_CASE_CATALOG.json':'docs/01/test_data/EXECUTION_CASE_CATALOG.json',
 'REQUIREMENT_TEST_TRACE.md':'docs/01/REQUIREMENT_TEST_TRACE.md',
}
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'qa';(p/'input').mkdir(parents=True);(p/'out').mkdir()
 for name,path in src.items():shutil.copyfile(repo/path,p/'input'/name)
 (p.parent/'d01-design').mkdir();shutil.copyfile(repo/'docs/01/design-20261218/design-audit.json',p.parent/'d01-design/design-audit.json')
 for name in ['generate_rule_fixtures.py','generate_catalog.py','generate_storage_fixtures.py','verify_qa.py']:
  shutil.copyfile(here/name,p/name);subprocess.run([sys.executable,str(p/name)],check=True)
 checks={}
 for f in (p/'out').iterdir():
  target=here/f.name
  checks[f.name]=target.is_file() and hashlib.sha256(f.read_bytes()).digest()==hashlib.sha256(target.read_bytes()).digest()
 print('file equality',sum(checks.values()),'/',len(checks),checks)
 if not all(checks.values()):raise SystemExit(1)
