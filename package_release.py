"""Build release archives from a clean tracked commit. No network calls."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256
import subprocess, re

def git(*args):
    return subprocess.check_output(['git',*args])

if git('status','--porcelain'):
    raise SystemExit('Commit changes in the private workspace before packaging.')
subprocess.run(['node','sync.cjs','--check'],check=True)
name='carousel-story-planner'
skill=Path('skills')/name
version=(skill/'VERSION').read_text().strip()
if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',version):
    raise SystemExit('Expected a stable semantic version')
out=Path('..')/('dist-'+name+'-'+version)
out.mkdir(exist_ok=False)
def archive(filename, entries):
    with ZipFile(out/filename,'w') as z:
        for dest,source in sorted(entries):
            info=ZipInfo(dest)
            info.external_attr=0o100644 << 16
            z.writestr(info,Path(source).read_bytes(),compress_type=ZIP_DEFLATED)
    with ZipFile(out/filename) as z:
        assert z.testzip() is None
        for dest,source in entries:
            assert z.read(dest)==Path(source).read_bytes()
terms=[(f,f) for f in ('LICENSE','NOTICE') if Path(f).is_file()]
files=git('ls-files','--',str(skill)).decode().splitlines()
archive(name+'.zip',[(str(Path(f).relative_to('skills')),f) for f in files]+[(name+'/'+a,b) for a,b in terms])
claude='claude-'+name+'.zip'
archive(claude,[(str(Path(f).relative_to('skills')),f) for f in files
                if 'agents' not in Path(f).parts]+[(name+'/'+a,b) for a,b in terms])
archive(name+'-'+version+'.zip',[
    ('worksheet.html','index.html'),('START.md','START.md'),('CHANGELOG.md','CHANGELOG.md'),
    ('bakery.json',skill/'references/bakery.json'),(name+'.zip',out/(name+'.zip')),(claude,out/claude)]+terms)
git('archive','--format=zip','--output='+str(out/'source.zip'),'HEAD')
(out/'SHA256SUMS').write_text(''.join(sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in sorted(out.glob('*.zip'))))
print(out.resolve(),git('rev-parse','HEAD').decode().strip())
