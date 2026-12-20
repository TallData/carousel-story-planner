import json, subprocess, sys, tempfile, os, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
skill=root/'skills/carousel-story-planner'
fixture=json.loads((skill/'references/bakery.json').read_text())
fixture['slides'][0].update(asset='Local photo to be supplied',rights='Verify permission',clearance='No asset')
for slide in fixture['slides'][1:]:
    slide.update(asset='No asset',clearance='No asset')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'sample.json'
    for data,expected in [(fixture,True),(dict(fixture,version=True),False),(dict(fixture,slides=[]),False),
                          (dict(fixture,extra='x'),False),(dict(fixture,checks=[0]*6),False)]:
        path.write_text(json.dumps(data))
        for args in [['node','scripts/validate.cjs'],[sys.executable,'scripts/validate.py'],[sys.executable,'scripts/check.py']]:
            env=dict(os.environ)
            if args[1].endswith('check.py'):
                env['PATH']=tmp
            proc=subprocess.run(args+[path],cwd=skill,env=env,capture_output=True)
            assert (proc.returncode==0)==expected
            if args[1].endswith('check.py'): assert b'Using Python' in proc.stdout
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
        page=browser.new_page()
        page.route('**/*',lambda r:r.fulfill(path=root/'index.html') if r.request.url=='http://localhost/' else r.abort())
        page.goto('http://localhost/')
        page.set_default_timeout(4000)
        def load(data):
            path.write_text(json.dumps(data))
            page.set_input_files('#file',path)
            page.click('#replace')
        load(fixture)
        page.reload()
        with page.expect_download() as d:page.click('#download')
        slides=json.loads(d.value.path().read_text())['slides']
        assert slides[0]['clearance']=='Pending'
        assert all('asset' not in s and s['clearance']=='No asset' for s in slides[1:])
        page.fill('#review','')
        page.select_option('[data-card="0-clearance"]','Cleared')
        assert 'actual asset' in page.inner_text('#readiness')
        page.fill('[data-card="0-asset"]','image.jpg')
        assert 'permission evidence' in page.inner_text('#readiness')
        for size in (3,5,7):
            page.click(f'[data-length="{size}"]')
            for i in range(size):
                page.fill(f'[data-card="{i}"]',f'Headline {i+1} with a short line of body copy.')
            page.fill('#review','Check print grouping')
            for fmt in ['A4','Letter']:
                pdf=page.pdf(format=fmt)
                pages=subprocess.check_output(['pdftotext','-','-'],input=pdf).decode().split('\f')
                assert any('Preflight QA' in text and 'Check print grouping' in text for text in pages)
                assert all(f'Headline {i+1}' in ''.join(pages) for i in range(size))
        browser.close()
print('RC2 normalization, validator parity, fallback and print tests passed')
