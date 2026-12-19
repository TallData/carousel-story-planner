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
    page.click('#preview button')
    alerts = []
    def dismiss(dialog):
        alerts.append(dialog.message)
        dialog.dismiss()
    page.once('dialog', dismiss)
    upload(dict(brief, slides=brief['slides'][:2]))
    assert download() == brief and alerts
    for size, sequence in maps.items():
        page.click(f'[data-length="{size}"]')
        assert [[s['role'],s['format']] for s in download()['slides']] == [s[:2] for s in sequence]
    page.set_viewport_size(dict(width=375, height=800))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.once('dialog', lambda d: d.accept())
    page.click('#reset')
    assert page.evaluate("localStorage.getItem('unrelated')") == 'keep'
    assert not download()['project']
    assert not errors, errors
    browser.close()
    print('Worksheet tests passed')
