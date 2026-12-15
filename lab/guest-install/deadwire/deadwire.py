#!/usr/bin/env python3
"""DEADWIRE // TOXIC SIGNAL READER. Guest keyword-search edition."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import shutil
import sys
import textwrap
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

class Palette:
    def __init__(self, enabled):
        self.enabled = enabled
    def c(self, text, code):
        colors = {'1;92':'1;38;5;118','1;96':'1;38;5;87','1;95':'1;38;5;141','2;95':'2;38;5;99','1;93':'1;38;5;190','1;97':'1;38;5;255','2;97':'2;38;5;151','1;91':'1;38;5;197'}
        return f"\033[{colors.get(code, code)}m{text}\033[0m" if self.enabled else text
    def rainbow(self, text):
        sequence = ['1;38;5;118','1;38;5;46','1;38;5;141','1;38;5;87','1;38;5;129','1;38;5;190']
        return ''.join(self.c(ch, sequence[i % len(sequence)]) for i,ch in enumerate(text)) if self.enabled else text

UA = 'Deadwire/1.0 (read-only research; standard-library HTTP client)'
def fetch(url, params, accept):
    request = Request(url + '?' + urlencode(params), headers={'User-Agent':UA,'Accept':accept})
    with urlopen(request, timeout=18) as response:
        return response.read()

def clean(s):
    return re.sub(r'\s+', ' ', str(s or '')).strip()

def valid_url(url):
    try:
        parts = urlsplit(url)
        return parts.scheme in ('http','https') and bool(parts.netloc)
    except ValueError:
        return False

def provider_mwmbl(query):
    data = json.loads(fetch('https://api.mwmbl.org/api/v2/search/', {'q':query}, 'application/json'))
    items = data if isinstance(data,list) else data.get('results',[])
    if not isinstance(items,list):
        raise ValueError('Unexpected Mwmbl result format')
    return [{'title':clean(item.get('title')) or '(Untitled)','url':clean(item.get('url')),
             'description':clean(item.get('description') or item.get('snippet')),
             'source':'MWMBL','query':query}
            for item in items if isinstance(item,dict) and valid_url(clean(item.get('url')))]

def provider_bing(query):
    root = ET.fromstring(fetch('https://www.bing.com/search', {'q':query,'format':'rss'}, 'application/rss+xml, application/xml, text/xml'))
    return [{'title':clean(item.findtext('title')) or '(Untitled)','url':clean(item.findtext('link')),
             'description':clean(item.findtext('description')),'source':'BING RSS','query':query}
            for item in root.findall('.//item') if valid_url(clean(item.findtext('link')))]

def save_outputs(records, topic):
    vault = Path.home()/'.local/share/deadwire/sessions'
    vault.mkdir(parents=True,exist_ok=True)
    safe = re.sub(r'[^a-zA-Z0-9_-]+','-',topic.lower()).strip('-')[:36] or 'search'
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    base = vault/f'{stamp}-{safe}'
    suffix = 1
    while base.with_suffix('.json').exists() or base.with_suffix('.txt').exists():
        base = vault/f'{stamp}-{safe}-{suffix}'
        suffix += 1
    payload = {'topic':topic,'saved_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'unique_url_count':len(records),'results':records}
    with base.with_suffix('.json').open('x',encoding='utf-8') as f:
        json.dump(payload,f,indent=2,ensure_ascii=False)
        f.write('\n')
    with base.with_suffix('.txt').open('x',encoding='utf-8') as f:
        f.write(f'DEADWIRE // TOXIC SIGNAL READER\nTOPIC: {topic}\nUNIQUE URLS: {len(records)}\n\n')
        for i,r in enumerate(records,1):
            f.write(f'[{i:03d}] {r["title"]}\n{r["url"]}\nSOURCE: {r["source"]} | QUERY: {r["query"]}\n{r["description"]}\n\n')
    return base.with_suffix('.json'),base.with_suffix('.txt')

def main():
    parser = argparse.ArgumentParser(description='DEADWIRE guest keyword research using Mwmbl and Bing RSS.')
    parser.add_argument('topic',nargs='?',help='Enter an educational word or phrase')
    parser.add_argument('--no-save',action='store_true',help='Do not write research session files')
    parser.add_argument('--no-color',action='store_true',help='Disable ANSI terminal colors')
    parser.add_argument('--page-size',type=int,default=50,help='Results per terminal page')
    parser.add_argument('--details',action='store_true',help='Show descriptions')
    args=parser.parse_args()
    if args.page_size<1:
        parser.error('--page-size must be at least 1')
    p=Palette(sys.stdout.isatty() and not args.no_color and not os.environ.get('NO_COLOR'))
    print('\n'+p.rainbow('▰'*61))
    print(p.rainbow('  D E A D W I R E  //  T O X I C  S I G N A L'))
    print(p.rainbow('▰'*61))
    topic=args.topic
    if not topic:
        if not sys.stdin.isatty():
            parser.print_help()
            return
        try:
            topic=input('  KEYWORD > ').strip()
        except EOFError:
            return
    if not topic:
        return
    print(p.c('  ◈ LIVE SOURCES  ','1;92')+p.c('MWMBL  +  BING RSS','1;96'))
    print(p.c('  ◈ TOPIC         ','1;92')+p.c(topic,'1;93'))
    print('  Distinct URLs are not guarantees of relevance or availability.')
    seen=set()
    records=[]
    for provider,fn in [('MWMBL',provider_mwmbl),('BING RSS',provider_bing)]:
        try:
            items=fn(topic)
            new=0
            for item in items:
                if item['url'] in seen:
                    continue
                seen.add(item['url'])
                records.append(item)
                new+=1
            print(p.c(f'  {provider:<8} returned {len(items)} | +{new} NEW','1;96'))
        except (HTTPError,URLError,TimeoutError,ValueError,ET.ParseError,OSError) as exc:
            print(p.c(f'  {provider} unavailable: {clean(str(exc))[:110]}','1;91'))
    total=len(records)
    page_size=args.page_size
    pages=max(1,(total+page_size-1)//page_size)
    width=min(max(shutil.get_terminal_size((90,24)).columns-9,32),105)
    def show_page(page):
        lo=page*page_size
        hi=min(lo+page_size,total)
        print('\n'+p.rainbow('═'*55))
        print(p.c(f'  {total} UNIQUE URLS FOUND | PAGE {page+1}/{pages}','1;92'))
        print(p.rainbow('═'*55))
        for idx in range(lo,hi):
            r=records[idx]
            print(p.c(f'  [{idx+1:03d}] {r["title"]}','1;97'))
            print(p.c('        ↳ '+r['url'],'1;96'))
            print(p.c('        ◈ '+r['source'],'1;92'))
            if args.details:
                for line in textwrap.wrap(r['description'],width=width,max_lines=2,placeholder='…'):
                    print('        '+line)
            print()
        if not total:
            print('  No URLs returned. Check provider reports above.')
    page=0
    while True:
        show_page(page)
        if pages<=1 or not(sys.stdin.isatty() and sys.stdout.isatty()):
            break
        try:
            choice=input('  [Enter/n] Next  [p] Previous  [q] Finish > ').strip().lower()
        except EOFError:
            break
        if choice in ('q','quit','exit'):
            break
        page=max(0,page-1) if choice in ('p','prev','previous') else min(pages-1,page+1)
    if args.no_save:
        print('  NO FILES WRITTEN')
    else:
        try:
            a,b=save_outputs(records,topic)
            print('  JSON → '+str(a))
            print('  TXT  → '+str(b))
        except OSError as exc:
            print('  Save warning: '+str(exc))
    print(p.rainbow('═'*61))

if __name__=='__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nInterrupted.',file=sys.stderr)
        sys.exit(130)
