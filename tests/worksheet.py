import json
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
refs = root / 'skills/carousel-story-planner/references'
brief = json.loads((refs / 'bakery.json').read_text())
maps = json.loads((refs / 'maps.json').read_text())
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.route('http://localhost/', lambda route: route.fulfill(path=root / 'index.html'))
    page.goto('http://localhost/')
    page.evaluate("localStorage.setItem('unrelated','keep')")
    def upload(data):
        page.set_input_files('#file', dict(name='test.json', mimeType='application/json',
                                           buffer=json.dumps(data).encode()))
    def download():
        with page.expect_download() as result:
            page.click('#download')
        return json.loads(result.value.path().read_text())

    page.set_default_timeout(3000)
    upload(brief)
    page.click('#replace')
    assert download() == brief
    page.fill('[data-card="0-visual"]', '<b>new photo</b>')
    page.reload()
    brief['slides'][0]['visual'] = '<b>new photo</b>'
    assert download() == brief
    upload(brief)
    page.click('#preview form button')
    alerts = []
    def dismiss(dialog):
        alerts.append(dialog.message)
        dialog.dismiss()
    page.once('dialog', dismiss)
    upload(dict(brief, slides=brief['slides'][:2]))
    assert download() == brief and alerts
    for size, sequence in maps.items():
        page.click(f'[data-length="{size}"]')
        assert [[s['role'],s['format']] for s in page.evaluate('current().slides')] == [s[:2] for s in sequence]
    page.set_viewport_size(dict(width=375, height=800))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.once('dialog', lambda d: d.accept())
    page.click('#reset')
    assert page.evaluate("localStorage.getItem('unrelated')") == 'keep'
    assert not page.evaluate('current().project')
    page.select_option('#template', 'Lead generation')
    assert page.locator('.card').count() == 5
    page.fill('#voice','Warm')
    page.fill('#guidelines','High contrast')
    page.fill('[data-card="0-asset"]','portrait.jpg 00:24')
    page.fill('[data-card="0-rights"]','License A')
    page.select_option('[data-card="0-clearance"]','Cleared')
    page.check('.check input')
    page.fill('[data-card="0-asset"]','replacement.jpg')
    assert 'cleared' in page.inner_text('#notice')
    page.reload()
    draft = download()
    assert 'rights' not in draft['slides'][0]
    assert draft['voice']=='Warm' and draft['guidelines']=='High contrast'
    assert draft['slides'][0]['clearance']=='Pending'
    draft['slides'][0]['clearance']='Cleared'
    draft['voice']='<b>Friendly</b>'
    upload(draft)
    page.wait_for_selector('#changes')
    assert 'Friendly' in page.inner_text('#changes') and not page.query_selector('#changes b')
    page.click('#replace')
    assert download()['slides'][0]['clearance']=='Pending'
    page.once('dialog',dismiss)
    page.click('#csv')
    assert 'Draft' in alerts[-1]
    page.once("dialog",dismiss)
    upload(dict(brief,template='Unknown'))
    page.wait_for_timeout(150)
    assert 'template' in alerts[-1]
    upload(brief)
    page.click('#replace')
    page.fill('#review','')
    page.fill('[data-card="0-asset"]','private.jpg')
    page.fill('[data-card="0-rights"]','Test license 24')
    page.select_option('[data-card="0-clearance"]','Cleared')
    page.fill('[data-card="1"]','="Hello",\nnew line')
    for check in page.locator('.check input').all():
        check.check()
    with page.expect_download() as result:
        page.click('#csv')
    import csv
    with result.value.path().open(newline='') as f:
        rows = list(csv.reader(f))
    assert len(rows)==4 and rows[2][1].startswith("'=")
    assert 'private.jpg' not in str(rows)
    def blocked():
        for check in page.locator('.check input').all():
            check.check()
        count = len(alerts)
        page.once('dialog', dismiss)
        page.click('#csv')
        assert len(alerts) == count+1 and 'Slide 1' in alerts[-1]
    page.fill('[data-card="0-asset"]','B.jpg')
    assert not page.input_value('[data-card="0-rights"]')
    assert page.locator('.check input:checked').count()==0
    page.reload()
    page.select_option('[data-card="0-clearance"]','Cleared')
    assert page.input_value('[data-card="0-clearance"]')=='Pending'
    blocked()
    page.fill('[data-card="0-rights"]','Shared license')
    page.reload()
    page.once('dialog',dismiss)
    page.select_option('[data-card="0-clearance"]','Cleared')
    assert page.input_value('[data-card="0-clearance"]')=='Pending'
    page.once('dialog',lambda d:d.accept())
    page.select_option('[data-card="0-clearance"]','Cleared')
    assert page.input_value('[data-card="0-clearance"]')=='Cleared'
    page.fill('[data-card="0-source"]','Changed source')
    assert page.input_value('[data-card="0-clearance"]') == 'Pending'
    blocked()
    page.fill('[data-card="0-rights"]','')
    page.select_option('[data-card="0-clearance"]','Cleared')
    blocked()
    page.fill('[data-card="0-asset"]','')
    assert page.locator('[data-card="0-clearance"] option').all_text_contents().count("No asset")==0
    blocked()
    for size in range(1,8):
        page.click(f'[data-length="{size}"]')
        page.fill('[data-card="0"]', f'Hook {size}')
    page.click('[data-length="3"]')
    active = download()
    upload(active)
    page.wait_for_selector('#loss')
    assert 'will be deleted: 1, 2, 4, 5, 6, 7' in page.inner_text('#loss')
    with page.expect_download() as saved:
        page.click('#protect')
    backup = json.loads(saved.value.path().read_text())
    assert len(backup['alternatives']) == 6
    page.click('#replace')
    page.click('[data-length="4"]')
    assert not page.input_value('[data-card="0"]')
    upload(backup)
    page.click('#replace')
    page.reload()
    assert page.input_value('[data-card="0"]') == 'Hook 3'
    for size in range(1,8):
        page.click(f'[data-length="{size}"]')
        assert page.input_value('[data-card="0"]') == f'Hook {size}'
    backup['alternatives'][0][0]['role']='wrong'
    page.once('dialog',dismiss)
    upload(backup)
    page.wait_for_timeout(200)
    assert 'role' in alerts[-1] and page.input_value('[data-card="0"]')=='Hook 7'
    assert not errors, errors
    assert not errors, errors
    browser.close()
    print('Worksheet tests passed')
