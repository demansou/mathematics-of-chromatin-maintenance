"""Serve growth/ on loopback port 3090 before running this optional UI test."""
from playwright.sync_api import sync_playwright


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path='/usr/bin/chromium')
    page = browser.new_page(viewport={'width': 1280, 'height': 940})
    errors = []
    page.on('pageerror', lambda exc: errors.append(exc))
    page.goto('http://127.0.0.1:3090/')

    def read(node):
        return page.locator('#'+node).inner_text()

    def set_value(node, value):
        page.locator('#'+node).fill(str(value))

    assert read('total') == '81.25%' and read('mean') == '1.083×'
    assert '28.57%' in read('note')
    page.click('#small')
    assert read('total') == '81.25%' and read('count') == '87.5'
    assert read('mean') == '0.929×'
    set_value('g',100)
    set_value('s',100)
    set_value('p',100)
    assert 'every loss share' in read('note')
    set_value('d',100)
    set_value('p',0)
    assert read('mean') == 'Undefined' and read('total') == '0%'
    page.set_viewport_size({'width': 360, 'height': 820})
    assert page.evaluate('document.body.scrollWidth <= innerWidth')
    page.click('#few')
    page.locator('#d').press('Home')
    assert read('total') == '125%'
    page.locator('#d').press('End')
    assert read('total') == '37.5%'
    set_value('g', 75)
    set_value('s', 100)
    assert 'stays below' in read('note')
    set_value('p', 100)
    set_value('s', 125)
    assert '50%' in read('note') and 'higher' in read('note')
    assert not errors
    browser.close()
    print('Growth explorer checks passed')
