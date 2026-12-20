"""Verify the local skill package in a temporary, credential-free Codex home."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

def check(home):
    target = home / '.agents/skills/carousel-story-planner'
    source = Path(__file__).resolve().parents[1] / 'skills/carousel-story-planner'
    shutil.copytree(source, target)
    for path in ['SKILL.md', 'references/templates.json', 'agents/openai.yaml']:
        assert (target / path).is_file(), path
    subprocess.run([os.sys.executable, 'scripts/validate.py', 'references/bakery.json'],
                   cwd=target, check=True)
    (home / '.codex').mkdir()
    work = home / 'work'
    work.mkdir()
    env = dict(PATH=os.environ['PATH'], HOME=str(home), CODEX_HOME=str(home/'.codex'))
    with subprocess.Popen(['codex','app-server'], env=env, cwd=work,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
        def call(method, params, number):
            print(json.dumps(dict(method=method, params=params, id=number)),
                  file=proc.stdin, flush=True)
            for line in proc.stdout:
                response = json.loads(line)
                if response.get('id') == number:
                    return response['result']
            raise RuntimeError('Codex stopped before responding')
        try:
            call('initialize', dict(clientInfo=dict(name='beta',version='4')), 1)
            print('{"method":"initialized"}', file=proc.stdin, flush=True)
            result = call('skills/list', dict(cwds=[str(work)],forceReload=True), 2)['data'][0]
            assert not result['errors'], result['errors']
            assert any(s['enabled'] and s['name']==target.name and
                       Path(s['path']).resolve()==(target/'SKILL.md').resolve()
                       for s in result['skills']), 'Skill missing or disabled'
            print('Clean install discovered and enabled. Automatic selection still requires a live session.')
        finally:
            proc.terminate()

with tempfile.TemporaryDirectory() as temp:
    check(Path(temp))
