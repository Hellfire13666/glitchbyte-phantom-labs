#!/usr/bin/env python3
import builtins
import argparse, json, re, sys, os, urllib.request, urllib.parse, urllib.error

COLOR=sys.stdout.isatty() and 'NO_COLOR' not in os.environ

def tint(s, rgb, bold=False):
    if not COLOR: return s
    return '\033['+('1;' if bold else '')+'38;2;'+';'.join(map(str,rgb))+'m'+s+'\033[0m'

def print(*args, **kwargs):
    if COLOR and kwargs.get('file', sys.stdout) is sys.stdout:
        args = tuple(tint(str(a), (128,255,0)) if '\033[' not in str(a) else a for a in args)
    builtins.print(*args, **kwargs)

def heading(s):
    print('\n'+tint(s,(192,38,255),True))
def note(level,s):
    palette={'OK':(128,255,0),'REVIEW':(221,170,255),'UNKNOWN':(221,170,255),'INFO':(128,255,0)}
    print('  '+tint('['+level+']',palette.get(level,(128,255,0)),True)+' '+tint(s,(128,255,0)))
def get(url, accept="application/json"):
    req=urllib.request.Request(url,headers={'Accept':accept,'User-Agent':'DomainInfo/2.0'})
    with urllib.request.urlopen(req,timeout=12) as r: return json.load(r)

def domain_prism(domain, html_file=None, report=None, module='02'):
    """Public registration summary and local HTML source viewer."""
    from pathlib import Path
    from html.parser import HTMLParser
    from html import escape
    heading('╔'+'═'*108+'╗')
    heading('║'+({'01':'MOD 01 // PRIVACY PRISM','02':'MOD 02 // DOMAIN PRISM','03':'MOD 03 // VIOLET VIEWER'}[module]).center(108)+'║')
    heading('╠'+'═'*108+'╣')
    print(tint('║'+ 'PUBLIC REGISTRATION  ◆  HTML VIEWER  ◆  VIOLET REPORTS'.center(108)+'║',(175,255,35)))
    heading('╚'+'═'*108+'╝')
    heading('[PUBLIC REGISTRATION]')
    def clean(value):
        return ''.join(c for c in str(value) if c.isprintable())
    summary = [('Domain', domain)]
    try:
        data = get('https://rdap.org/domain/'+domain)
        summary.append(('Status', ', '.join(data.get('status', []))))
        for event in data.get('events', []):
            if event.get('eventAction') in ('registration','expiration','last changed'):
                summary.append((event['eventAction'], clean(event.get('eventDate',''))))
    except (OSError, ValueError, TypeError, AttributeError):
        summary.append(('RDAP', 'Unavailable'))
    for key, value in summary:
        print('  '+clean(key)+': '+clean(value))
    if module=='01':
        heading('[PRIVACY EDUCATION]')
        for message in ('Review your registrar account privacy settings and renewal dates.','Use multifactor authentication and keep recovery information current.','Review your own published privacy notice and consent preferences.','Registration status alone does not establish security or ownership identity.'):
            note('INFO',message)
    source = ''
    if html_file:
        heading('[LOCAL HTML VIEWER]')
        try:
            with Path(html_file).open('rb') as f:
                raw = f.read(2097153)
            if len(raw)>2097152:
                note('REVIEW','HTML file exceeds 2 MiB; not loaded.')
                return 1
            source = raw.decode('utf-8', errors='replace')
        except OSError:
            note('UNKNOWN','Unable to read the selected HTML file.')
            return 1
        class Metadata(HTMLParser):
            def __init__(self):
                super().__init__(); self.title=[]; self.in_title=False; self.description=''
            def handle_starttag(self, tag, attrs):
                a=dict(attrs)
                if tag=='title': self.in_title=True
                if tag=='meta' and (a.get('name') or '').lower()=='description': self.description=a.get('content') or ''
            def handle_endtag(self,tag):
                if tag=='title': self.in_title=False
            def handle_data(self,data):
                if self.in_title: self.title.append(data)
        parser=Metadata(); parser.feed(source); parser.close()
        summary.extend([('Title',clean(''.join(parser.title))),('Description',clean(parser.description))])
        for key,value in summary[-2:]: print('  '+key+': '+value)
        heading('[SOURCE / READ ONLY]')
        for i,line in enumerate(source.splitlines(),1):
            safe=''.join(c for c in line if c.isprintable() or c=='\t')
            print(tint(f'{i:05d} | ',(192,38,255))+tint(safe,(128,255,0)))
        note('INFO','Local source only; scripts and external resources are not executed.')
    else:
        note('INFO','Use --html-file to view a locally saved HTML page.')
    if report:
        rows=''.join('<dt>'+escape(clean(k))+'</dt><dd>'+escape(clean(v))+'</dd>' for k,v in summary)
        document='<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'"><title>Domain Prism</title><style>body{background:radial-gradient(ellipse at top,#39205d,#100b19 60%);color:#a8ff65;font:16px monospace;padding:2rem;max-width:1100px;margin:auto}img{width:100%;height:auto;border-radius:12px}dl{padding:24px;border:1px solid #a56bdf;background:#21132e;border-radius:12px}h1,h2,dt{color:#d29aff}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#1b1128;padding:1rem}dd{margin-bottom:1rem}</style><h1>DOMAININFO // VIOLET VIEWER</h1><dl>'+rows+'</dl><h2>Local HTML source</h2><pre>'+escape(source)+'</pre></html>'
        art=Path(__file__).with_name('Neon Orchid Glitch Interface.png')
        if art.is_file():
            import base64
            picture=base64.b64encode(art.read_bytes()).decode('ascii')
            document=document.replace('<h1>','<img alt="Purple Venom glitter orchid" src="data:image/png;base64,'+picture+'"><h1>',1)
        try:
            with Path(report).open('x',encoding='utf-8') as f: f.write(document)
            note('OK','Report saved; open manually in your browser.')
        except OSError:
            note('REVIEW','Report could not be created; existing files are not overwritten.')
            return 1
    return 0

def main():
    from purple_venom_banner import render_banner
    p=argparse.ArgumentParser(description='Purple Venom guest: public registration and local HTML viewer')
    p.add_argument('domain',nargs='?'); p.add_argument('--module',choices=['01','02','03'],default=None); p.add_argument('--html-file'); p.add_argument('--report'); p.add_argument('--banner',action='store_true')
    a=p.parse_args()
    if a.banner:
        render_banner()
        return 0
    interactive = not a.domain
    if interactive:
        if not sys.stdin.isatty(): p.error('Enter a domain')
        render_banner()
        if a.module is None:
            heading('◆ SELECT MODULE')
            print('01 // PRIVACY PRISM')
            print('02 // DOMAIN PRISM')
            print('03 // VIOLET VIEWER')
            print('00 // EXIT')
            choice=input('SELECT ▸ ').strip()
            if choice in ('0','00'): return 0
            if choice not in ('1','01','2','02','3','03'): p.error('Choose 01, 02, 03 or 00')
            a.module=choice.zfill(2)
        a.domain=input('DOMAIN ▸ ').strip()
        if a.domain=='00': return 0
        if not a.html_file:
            a.html_file=input('LOCAL HTML FILE (optional) ▸ ').strip() or None
    a.module=a.module or '02'
    domain=a.domain.lower().strip().rstrip('.')
    if not re.fullmatch(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}',domain): p.error('Enter a valid domain name')
    if a.module=='03' and not a.report:
        from datetime import datetime
        from pathlib import Path
        a.report=str(Path.cwd()/('PURPLE-VENOM-'+datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'.html'))
    result=domain_prism(domain,a.html_file,a.report,a.module)
    if result==0 and a.module=='03':
        print('REPORT ▸ '+str(a.report))
        if interactive and input('OPEN IN FIREFOX? [y/N] ▸ ').strip().lower() in ('y','yes'):
            import shutil, subprocess
            from pathlib import Path
            browser=shutil.which('firefox')
            if browser:
                subprocess.Popen([browser,Path(a.report).resolve().as_uri()])
            else:
                note('INFO','Firefox not found. Open the report manually.')
    return result
if __name__=='__main__': sys.exit(main())

