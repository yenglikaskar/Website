from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json, subprocess
root=Path(__file__).resolve().parents[1]; site=root/'site'; out=root/'docs'; results=[]
pages={'en':'index.html','ru':'ru.html','kk':'kk.html'}; ids=['home','education','learning','interests','projects','future','contact']
html={l:(site/f).read_text() for l,f in pages.items()}; dom={l:BeautifulSoup(s,'html.parser') for l,s in html.items()}; css=(site/'style.css').read_text(); js=(site/'app.js').read_text()
def check(x): assert x
def test(id,desc,fn):
    try: fn(); results.append([id,desc,'PASS'])
    except Exception as e: results.append([id,desc,'FAIL: '+str(e)[:180]])
def nav():
    for d in dom.values():
        check([a['href'] for a in d.select('.navigation a')]==['#'+i for i in ids]);check(all(len(d.select('#'+i))==1 for i in ids))
test('T01','All seven navigation targets (static)',nav)
for idx,l in enumerate(pages,2):
    def meta(l=l):
        d=dom[l];check(d.html['lang']==l);check(d.title.text.startswith('Askar Yenglik'));check(d.select_one('meta[charset]')['charset']=='utf-8');check(d.select_one('.lang[aria-current=page]')['lang']==l);check(len(d.select('main section'))==7)
    test(f'T{idx:02}',f'{l} metadata and sections (static)',meta)
def langs():
    for d in dom.values():
        check({a['lang']:a['href'] for a in d.select('.lang')}==pages)
test('T05','All nine language link targets exist (static)',langs)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); q=b.new_page(reduced_motion='reduce'); errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
    def load(l='en',script=False):
        d=BeautifulSoup(html[l],'html.parser')
        for el in d.select('link,script'): el.decompose()
        q.set_content(str(d));q.add_style_tag(content=css)
        if script:q.add_script_tag(content=js)
    for w,tid in [(1280,'T06'),(375,'T07'),(320,'T08')]:
        def responsive(w=w):
            q.set_viewport_size({'width':w,'height':850})
            for l in pages:
                load(l);check(q.evaluate('document.documentElement.scrollWidth <= innerWidth'))
        test(tid,f'No overflow at {w}px in all languages (DOM)',responsive)
    def details():
        load();q.locator('summary').click();check(q.locator('details').get_attribute('open') is not None);q.locator('summary').click();check(q.locator('details').get_attribute('open') is None)
    test('T09','Project details expand/collapse (DOM)',details)
    def keyboard():
        load();q.keyboard.press('Tab');check(q.locator(':focus').get_attribute('class')=='skip');check(q.locator('.skip').is_visible())
    test('T10','Keyboard focus reaches skip link (DOM)',keyboard)
    def script_init():
        load(script=True);check(q.locator('.lang[lang=ru]').get_attribute('href')=='ru.html#home');check(q.locator('.lang[lang=kk]').get_attribute('href')=='kk.html#home')
    test('T11','Script initializes language anchor (DOM)',script_init)
    def syntax():
        subprocess.run(['node','--check',str(site/'app.js')],check=True,capture_output=True)
    test('T12','JavaScript syntax (Node)',syntax)
    def privacy():
        for d in dom.values(): check(not d.select('form,input,iframe'));check(d.select_one('a.external')['href']=='https://kbtu.edu.kz/')
        check('localStorage' not in js and 'sessionStorage' not in js)
    test('T13','No forms/storage; external link target (static)',privacy)
    test('T14','No JavaScript runtime errors in injected DOM',lambda:check(not errors))
    def chars():
        check('ҚБТУ' in dom['kk'].get_text());check('КБТУ' in dom['ru'].get_text())
    test('T15','Kazakh and Cyrillic characters (static)',chars)
    def assets():
        for d in dom.values():
            for e in d.select('link[href],script[src]'): check((site/(e.get('href') or e.get('src'))).is_file())
    test('T16','All referenced local asset files exist (static)',assets)
    def courses():
        for l,d in dom.items():
            check('Prometheus' in d.select_one('#learning').get_text());check('Calculus' in d.select_one('#learning').get_text());check({'en':'Business analyst','ru':'Бизнес-аналитик','kk':'Бизнес-талдаушы'}[l] in d.select_one('#future').get_text())
    test('T17','Updated courses and career goal in all three languages (static)',courses)
    q.set_viewport_size({'width':1280,'height':900});load();q.screenshot(path=str(out/'desktop.png'),full_page=True)
    q.set_viewport_size({'width':375,'height':850});load('kk');q.screenshot(path=str(out/'mobile.png'),full_page=True)
    b.close()
(out/'test-results.json').write_text(json.dumps(results,indent=2));print('\n'.join(' | '.join(r) for r in results))
