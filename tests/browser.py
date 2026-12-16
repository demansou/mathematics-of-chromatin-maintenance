from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 t=b.new_page();errors=[];t.on('pageerror',lambda e:errors.append(e));t.goto('http://127.0.0.1:3089/')
 print(t.locator('#summary').inner_text())
 assert t.locator('svg circle[role=button]').count()>70
 before=t.locator('h2').inner_text();t.locator('svg circle[role=button]').first.click(timeout=3000);assert t.locator('h2').inner_text()!=before
 for opt in ['out','incoming','review','transfer']:
  t.select_option('#mode',opt);print(opt,t.locator('#count').inner_text())
  assert t.locator('aside button').count()>0
 t.fill('#query','Simpson');assert t.locator('aside button').count()==2
 t.locator('aside button').last.click(timeout=2000);print(t.locator('h2').inner_text())
 t.set_viewport_size({'width':390,'height':820})
 t.fill('#query','');t.select_option('#seed','W2623322007')
 assert t.evaluate('document.body.scrollWidth<=innerWidth')
 t.fill('#query','nonsense-abcxyz');assert t.locator('h2').inner_text()=='No matching papers'
 assert not errors
 b.close()
