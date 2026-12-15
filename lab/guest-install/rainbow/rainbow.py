#!/usr/bin/env python3
"""SCARLETVOID color-only front-end. Underlying intel.py and outputs remain untouched."""
import argparse
import datetime as dt
import os
from pathlib import Path
import re
import subprocess
import sys
import textwrap
import uuid

RESET = '\x1b[0m'
BOLD = '\x1b[1m'
PALETTES = {
    # Every palette contains true rainbow bands for long abstract paragraphs.
    'prism': {'titles': [201, 51, 118, 214, 207, 45, 226],
              'bands': [201, 51, 118, 226, 208, 213, 45, 177],
              'source': 118, 'url': 51, 'date': 214, 'author': 213,
              'saved': 87, 'warning': 203, 'label': 117},
    'aurora': {'titles': [50, 207, 81, 118, 213, 45, 226],
               'bands': [50, 81, 207, 118, 226, 213, 45, 208],
               'source': 50, 'url': 81, 'date': 220, 'author': 207,
               'saved': 50, 'warning': 203, 'label': 111},
    'cobalt': {'titles': [39, 51, 207, 117, 213, 226, 45],
               'bands': [39, 51, 213, 118, 226, 207, 81, 208],
               'source': 81, 'url': 117, 'date': 221, 'author': 213,
               'saved': 51, 'warning': 203, 'label': 117},
}

# Preserve text exactly: only ANSI color is added. Never write ANSI into output.txt.
def rainbow_bands(text, codes, record_no=0, words_per_band=7):
    pieces = re.findall(r'\S+|\s+', text)
    result = []
    word_index = 0
    for piece in pieces:
        if piece.isspace():
            result.append(piece)
            continue
        idx = ((record_no - 1) + word_index // words_per_band) % len(codes)
        result.append(color(codes[idx], piece))
        word_index += 1
    return ''.join(result)

def color(code, s, enabled=True, bold=False):
    return f'\x1b[{"1;" if bold else ""}38;5;{code}m{s}{RESET}' if enabled else s

def format_line(line, record_no, palette, enabled):
    """Decorate the complete unmodified source line with vivid color bands."""
    if not enabled:
        return line
    s = line.lstrip()
    p = PALETTES[palette]
    leading = line[:len(line)-len(s)]
    if s.startswith(('[SOURCE]', '[PAGE]')):
        return leading + rainbow_bands(s, p['bands'], record_no, words_per_band=4)
    if s.startswith(('[WARN]', '[STOP]', '[ERROR]')):
        return color(p['warning'], line, bold=True)
    if s.startswith(('[SESSION]', '[TOTAL]', '[SOURCE COUNTS]', '[SAVED')):
        return leading + rainbow_bands(s, p['bands'], record_no, words_per_band=3)
    if re.match(r'^\d{4,} \[', s):
        return color(p['titles'][(record_no - 1) % len(p['titles'])], line, bold=True)
    for prefix, key in [('URL:', 'url'), ('DATE:', 'date'), ('AUTHORS:', 'author')]:
        if s.startswith(prefix):
            return leading + color(p[key], prefix, bold=True) + rainbow_bands(s[len(prefix):], p['bands'], record_no, 5)
    if s.startswith('DETAILS:'):
        return leading + color(p['titles'][(record_no-1) % len(p['titles'])], 'DETAILS:', bold=True) + rainbow_bands(s[len('DETAILS:'):], p['bands'], record_no, 7)
    if 'SCARLETVOID //' in s or s.startswith('===='):
        return rainbow_bands(line, p['bands'], record_no, 2)
    return line

def demo(palette, use_color):
    samples = [
        '[SOURCE] Wikipedia // requesting public records',
        '[PAGE] 1 received 50 source records | unique merged: 50',
        '0001 [Wikipedia] Cyber threat intelligence',
        '  URL: https://en.wikipedia.org/wiki/Cyber_threat_intelligence',
        '  DATE: 2026-11-13',
        '  AUTHORS: Public research contributor',
        '  DETAILS: Rainbow research summaries now move between hot pink, electric cyan, toxic green, solar yellow, bright orange, violet and sky blue. Every word stays in the terminal and the complete plain-text log is preserved for later reading. The different colors continue all the way through long paragraphs.',
        '0002 [Crossref] Defensive research and network security',
        '  URL: https://doi.org/example-placeholder',
        '  DATE: 2025-11-01',
        '  AUTHORS: Sample Researcher',
        '  DETAILS: This is another colorful demonstration paragraph for checking the full spectrum of text bands. These are illustrative examples only, not live research findings.',
        '0003 [OpenAlex] Open cybersecurity research overview',
        '  URL: https://openalex.org/example-placeholder',
        '  DETAILS: Cyan, violet, bright green, magenta, yellow and orange rotate through the full abstract text while titles remain distinct.',
        '[TOTAL] 446 unique records (illustrative)',
        '[SAVED JSON] full report stored in research vault (illustrative)',
    ]
    print('SCARLETVOID // COLOR PREVIEW // NO NETWORK REQUESTS', flush=True)
    print('Palette:', palette)
    for line in samples:
        match = re.match(r'^(\d{4}) \[', line)
        n = int(match.group(1)) if match else 0
        print(format_line(line, n, palette, use_color))

def main():
    parser = argparse.ArgumentParser(description='Vivid rainbow research printout, full plain-text log; never changes intel.py')
    parser.add_argument('query', nargs='?')
    parser.add_argument('--per-source', type=int, default=100)
    parser.add_argument('--sources')
    parser.add_argument('--intel', type=Path)
    parser.add_argument('--history', action='store_true')
    parser.add_argument('--no-color', action='store_true')
    parser.add_argument('--palette', choices=sorted(PALETTES), default='prism')
    parser.add_argument('--preview', action='store_true', help='print example colors only; no network or files')
    parser.add_argument('--replay', type=Path, help='color an existing output.txt without new search or changing file')
    args = parser.parse_args()
    use_color = not args.no_color and os.environ.get('NO_COLOR') is None and sys.stdout.isatty()
    if args.preview:
        demo(args.palette, use_color)
        return 0
    if args.replay:
        path = args.replay.expanduser()
        if not path.is_file():
            parser.error(f'log not found: {path}')
        counter = 0
        with path.open('r', encoding='utf-8', errors='replace') as f:
            for line in f:
                s = line.rstrip('\n')
                m = re.match(r'^\s*(\d{4,}) \[', s)
                if m: counter = int(m.group(1))
                print(format_line(s, counter, args.palette, use_color))
        return 0
    if not args.query and not args.history:
        parser.error('enter a research topic, use --history, --preview or --replay')
    if args.per_source < 1 or args.per_source > 300:
        parser.error('--per-source must be 1 to 300')
    here = Path(__file__).resolve().parent
    intel = (args.intel or (here.parent / 'SCARLETVOID-MODULE-FUSION-v0.5-WIDE-INTEL-ISOLATED' / 'intel.py')).expanduser().resolve()
    if not intel.is_file():
        parser.error(f'intel.py not found: {intel}')
    cmd = [sys.executable, str(intel)]
    if args.history:
        cmd.append('--history')
    else:
        cmd += [args.query, '--per-source', str(args.per_source)]
        if args.sources: cmd += ['--sources', args.sources]
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    run_dir = Path.home() / 'Downloads' / 'SCARLETVOID-RAINBOW-OUTPUTS' / f'{stamp}-{uuid.uuid4().hex[:6]}'
    run_dir.mkdir(mode=0o700, parents=True, exist_ok=False)
    capture = run_dir / 'output.txt'
    print(color(PALETTES[args.palette]['label'], f'SCARLETVOID // {args.palette.upper()} RAINBOW WIDE INTEL', use_color, True), flush=True)
    print('Full text:', capture, '\nOriginal research engine unchanged.\n', flush=True)
    record_no = 0
    exit_code = 1
    with capture.open('x', encoding='utf-8') as log:
        log.write('SCARLETVOID // FULL WIDE INTEL OUTPUT\n')
        log.write(f'UTC: {stamp}\nCOMMAND: {cmd!r}\n\n')
        try:
            with subprocess.Popen(cmd, cwd=intel.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', bufsize=1) as proc:
                for line in proc.stdout:
                    log.write(line)
                    log.flush()
                    s = line.rstrip('\n')
                    m = re.match(r'^\s*(\d{4,}) \[', s)
                    if m: record_no = int(m.group(1))
                    print(format_line(s, record_no, args.palette, use_color), flush=True)
                exit_code = proc.wait()
        except KeyboardInterrupt:
            print('\n[STOP] Interrupted; partial output.txt preserved.', file=sys.stderr)
            exit_code = 130
        except OSError as exc:
            print(f'[ERROR] {exc}', file=sys.stderr)
        log.write(f'\n[RAINBOW EXIT CODE] {exit_code}\n')
    print('\nComplete uncolored transcript:', capture)
    print('Original JSON / CSV / green HTML files: saved by intel.py as before.')
    return exit_code

if __name__ == '__main__':
    sys.exit(main())
