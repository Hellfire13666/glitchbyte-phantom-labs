#!/usr/bin/env python3
"""TOXICSTING // VENOM SIGNAL | public keyword discovery, no username profiling."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import shutil
import sys
import textwrap
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

UA='ToxicSting-WordSearch/1.0 (public keyword research; polite read-only client)'
PALETTE={'acid':'\033[38;5;118m','green':'\033[38;5;46m','uv':'\033[38;5;141m','pink':'\033[38;5;201m','ice':'\033[38;5;159m','white':'\033[38;5;255m','gray':'\033[38;5;245m','gold':'\033[38;5;190m'}
COLOR=sys.stdout.isatty() and not os.environ.get('NO_COLOR')
def ink(s,shade): return PALETTE[shade]+str(s)+'\033[0m' if COLOR else str(s)
def clean(v): return re.sub(r'\s+',' ',str(v or '')).strip()
def valid_url(u):
    try:
        p=urlsplit(u)
        return p.scheme in ('http','https') and bool(p.netloc)
    except ValueError: return False

def fetch(url,params,accept):
    request=Request(url+'?'+urlencode(params),headers={'User-Agent':UA,'Accept':accept})
    with urlopen(request,timeout=18) as resp: return resp.read()

def mwmbl(query):
    data=json.loads(fetch('https://api.mwmbl.org/api/v2/search/',{'q':query},'application/json'))
    items=data if isinstance(data,list) else data.get('results',[])
    if not isinstance(items,list): raise ValueError('Unexpected Mwmbl format')
    return [{'title':clean(x.get('title')) or '(Untitled)','url':clean(x.get('url')),
             'description':clean(x.get('description') or x.get('snippet')),'source':'MWMBL','query':query}
            for x in items if isinstance(x,dict) and valid_url(clean(x.get('url')))]

def bing(query):
    root=ET.fromstring(fetch('https://www.bing.com/search',{'q':query,'format':'rss'},'application/rss+xml, text/xml'))
    return [{'title':clean(x.findtext('title')) or '(Untitled)','url':clean(x.findtext('link')),
             'description':clean(x.findtext('description')),'source':'BING RSS','query':query}
            for x in root.findall('.//item') if valid_url(clean(x.findtext('link')))]

def variants(topic,level):
    """Expand semantically, not with unrelated generic terms."""
    t=clean(topic)
    if level==1: return [t]
    queries=[t, f'"{t}"', f'{t} resources', f'{t} research']
    if level>=3: queries += [f'{t} guides',f'{t} documentation',f'{t} news']
    return list(dict.fromkeys(queries))

def is_related(item,topic):
    """Conservative screening for web results. Not an identity check or page verification."""
    terms=[x.lower() for x in re.findall(r'[A-Za-z0-9_]{3,}',topic)]
    if not terms: return True
    data=' '.join([item['title'],item['url'],item['description']]).lower()
    hits=sum(1 for t in set(terms) if t in data)
    return hits >= (1 if len(set(terms)) == 1 else min(2,len(set(terms))))

def filename_safe(t): return re.sub(r'[^A-Za-z0-9_-]+','-',t.lower()).strip('-')[:45] or 'search'

def save(records,stats,topic):
    dest=Path.home()/'.local/share/toxicsting/sessions'
    dest.mkdir(parents=True,exist_ok=True)
    base=dest/(dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+filename_safe(topic))
    n=1
    while base.with_suffix('.json').exists() or base.with_suffix('.txt').exists():
        base=base.with_name(base.name+f'-{n}'); n+=1
    payload={'tool':'TOXICSTING // VENOM SIGNAL','topic':topic,'saved_utc':dt.datetime.now(dt.timezone.utc).isoformat(),
             'unique_url_count':len(records),'provider_reports':stats,'results':records,
             'notice':'Search results are unverified URLs, not proof of a working page or a person.'}
    base.with_suffix('.json').write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    with base.with_suffix('.txt').open('w',encoding='utf-8') as f:
        f.write(f'TOXICSTING // VENOM SIGNAL\nTOPIC: {topic}\nUNIQUE URLS: {len(records)}\n\n')
        for i,x in enumerate(records,1):
            f.write(f'[{i:03}] {x["title"]}\n{x["url"]}\nSOURCE: {x["source"]} | QUERY: {x["query"]}\n')
            if x['description']: f.write(x['description']+'\n')
            f.write('\n')
    return base.with_suffix('.json'),base.with_suffix('.txt')

def banner():
    width=69
    print('\n '+ink('▄'*width,'green'))
    print(' '+ink('▓▓','uv')+'  '+ink('T O X I C S T I N G','acid')+'  '+ink('//','pink')+'  '+ink('V E N O M   S I G N A L','white')+'  '+ink('▓▓','uv'))
    print(' '+ink('▀'*width,'green'))
    print(' '+ink('☣  SIGNAL GRID  ╱╱  ACID × ULTRAVIOLET','uv'))
    print(' '+ink('KEYWORD RESEARCH  //  PUBLIC WEB DISCOVERY','acid')+'\n')

def manual():
    banner()
    print(ink(' [01] KEYWORD SEARCH','acid')+'          Enter any word or phrase')
    print(ink(' [02] DEEP SEARCH','uv')+'             Search related phrases and deduplicate')
    print(ink(' [03] SOURCE MATRIX','ice')+'           Check public-source information')
    print(ink(' [04] VENOM VAULT','acid')+'             Open saved result list')
    print(ink(' [05] FIELD MANUAL','uv')+'            Help and commands')
    print('\n'+ink(' Direct examples:','acid'))
    print(' toxicsting "open source intelligence"')
    print(' toxicsting "internet privacy" --depth 3 --details')
    print(' toxicsting "search engines" --no-save')
    print(' [Enter] Next page    [p] Previous    [q] Finish & save')
    print(' Saves: ~/.local/share/toxicsting/sessions/\n')

def list_vault():
    directory=Path.home()/'.local/share/toxicsting/sessions'
    print(ink('\n  VENOM VAULT // RECENT SESSIONS','acid'))
    if not directory.exists(): print('  No saved sessions.'); return
    items=sorted(directory.glob('*.json'),reverse=True)[:25]
    for file in items: print('  '+file.name)
    if not items: print('  No saved sessions.')
    print('  '+str(directory))

def run(topic,depth=2,extras=None,page_size=50,details=False,no_save=False,no_color=False):
    global COLOR
    COLOR=COLOR and not no_color
    qs=list(dict.fromkeys(variants(topic,depth)+[clean(q) for q in (extras or []) if clean(q)]))
    banner()
    print(ink(f'  TOPIC         {topic}','white'))
    print(ink(f'  SOURCE ARRAY  MWMBL + BING RSS  //  {len(qs)} QUERIES','ice'))
    print(ink(f'  READER        {page_size} RESULTS / PAGE','uv'))
    print(ink('  NOTE          Genuine provider URLs; relevance and availability are not guaranteed.','gray'))
    seen=set(); records=[]; stats=[]
    for i,q in enumerate(qs,1):
        print('\n'+ink(f'  ╺━━ FREQUENCY {i:02}/{len(qs):02}  ','uv')+ink(q,'white'))
        if i>1: time.sleep(1.2)
        for source,fn in [('MWMBL',mwmbl),('BING RSS',bing)]:
            try:
                results=fn(q)
                accepted=0; rejected=0; dupe=0
                for item in results:
                    if not is_related(item,topic): rejected+=1; continue
                    if item['url'] in seen: dupe+=1; continue
                    seen.add(item['url']);records.append(item);accepted+=1
                stats.append({'source':source,'query':q,'returned':len(results),'new':accepted,'screened_out':rejected,'duplicates':dupe})
                print('  '+ink(f'◈ {source:<9}','acid')+f' {len(results):>3} raw  '+ink(f'+{accepted:>3} NEW','green')+ink(f'  {rejected} off-topic  {dupe} duplicates','gray'))
            except (HTTPError,URLError,TimeoutError,ValueError,ET.ParseError,OSError) as e:
                err=clean(str(e))[:100]
                stats.append({'source':source,'query':q,'error':err})
                print('  '+ink(f'◈ {source:<9} ERROR: {err}','pink'))
    total=len(records); pages=max(1,(total+page_size-1)//page_size)
    width=min(max(shutil.get_terminal_size((96,24)).columns-10,40),115)
    def clipped(t): return t if len(t)<=width else t[:width-1]+'…'
    def render(pg):
        lo=pg*page_size;hi=min(total,lo+page_size)
        print('\n'+ink('═'*62,'uv'))
        print(ink(f'  {total} UNIQUE WEB LINKS  //  PAGE {pg+1}/{pages}  //  {lo+1 if total else 0}-{hi}','acid'))
        print(ink('═'*62,'uv'))
        if total==0: print('  No matching public search results. Check provider reports above.')
        for n in range(lo,hi):
            x=records[n]
            print(ink(f'  [{n+1:03}] ','gold')+ink(clipped(x['title']),'white'))
            print(ink('        ↳ '+clipped(x['url']),'green'))
            print(ink('        ◈ '+x['source']+'  •  '+x['query'],'uv'))
            if details and x['description']:
                for line in textwrap.wrap(x['description'],width=width,max_lines=2,placeholder='…'): print(ink('        '+line,'gray'))
            print()
    if sys.stdin.isatty() and sys.stdout.isatty() and total>page_size:
        pg=0
        while True:
            render(pg)
            try: choice=input(ink('  [Enter/n] Next  [p] Previous  [q] Finish & save > ','acid')).strip().lower()
            except EOFError: break
            if choice in ('q','quit','exit'): break
            if choice in ('p','prev'): pg=max(0,pg-1)
            else: pg=min(pages-1,pg+1)
    else:
        render(0)
        if pages>1: print(ink('  Noninteractive view: first page only; exports contain all results.','gray'))
    print(ink(f'  {total} DISTINCT URLS  //  {sum(1 for r in stats if "error" in r)} PROVIDER ERRORS','acid'))
    if no_save: print('  NO FILES WRITTEN')
    else:
        try:
            a,b=save(records,stats,topic)
            print(ink('  JSON → '+str(a),'ice'))
            print(ink('  TXT  → '+str(b),'ice'))
        except OSError as e: print(ink('  SAVE ERROR: '+str(e),'pink'))

def interactive():
    while True:
        manual()
        try: cmd=input(ink('  VENOM GRID ▸ ','acid')).strip().lower()
        except (EOFError,KeyboardInterrupt): print();return
        if cmd in ('0','q','quit','exit'): return
        if cmd in ('1','01','2','02'):
            try: topic=input(ink('  KEYWORD ▸ ','acid')).strip()
            except EOFError: return
            if topic: run(topic,depth=3 if cmd in ('2','02') else 1)
            try: input('  [Enter] RETURN TO SIGNAL GRID ▸ ')
            except EOFError: return
        elif cmd in ('3','03'):
            print('  MWMBL: independent web index; no key, results vary by query.')
            print('  Bing RSS: public XML search feed; may return unrelated results.')
            print('  URLs are public leads, not verified live pages.')
            input('  [Enter] RETURN ▸ ')
        elif cmd in ('4','04'):
            list_vault(); input('  [Enter] RETURN ▸ ')
        elif cmd in ('5','05'): input('  [Enter] RETURN ▸ ')

def main():
    parser=argparse.ArgumentParser(description='TOXICSTING keyword web research. No handle/profile lookups.')
    parser.add_argument('topic',nargs='?',help='Any public web-search word or phrase; omit for menu')
    parser.add_argument('--depth',type=int,choices=(1,2,3),default=2,help='1=single query, 2=4 queries (default), 3=7 related queries')
    parser.add_argument('--query',action='append',help='Additional explicit keyword query; repeatable')
    parser.add_argument('--page-size',type=int,default=50,help='Reader page size (default: 50)')
    parser.add_argument('--details',action='store_true',help='Print search descriptions')
    parser.add_argument('--no-save',action='store_true',help='Do not save session files')
    parser.add_argument('--no-color',action='store_true',help='Disable ANSI')
    parser.add_argument('--how-to',action='store_true',help='Show menu and usage')
    a=parser.parse_args()
    if a.page_size<1: parser.error('--page-size must be 1 or more')
    if a.how_to: manual(); return
    if a.topic: run(a.topic,a.depth,a.query,a.page_size,a.details,a.no_save,a.no_color)
    else: interactive()

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: print('\nInterrupted. No existing tools changed.',file=sys.stderr);sys.exit(130)
