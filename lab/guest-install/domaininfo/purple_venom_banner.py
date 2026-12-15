#!/usr/bin/env python3
"""Offline, native terminal typography preview."""
import shutil
import sys

GLYPHS = {
'D': ('███ ', '█  █', '█  █', '█  █', '███ '),
'O': (' ██ ', '█  █', '█  █', '█  █', ' ██ '),
'M': ('█   █','██ ██','█ █ █','█   █','█   █'),
'A': (' ██ ', '█  █', '████', '█  █', '█  █'),
'I': ('███',' █ ',' █ ',' █ ','███'),
'N': ('█  █','██ █','█ ██','█  █','█  █'),
'F': ('████','█   ','███ ','█   ','█   '),
}

def render_banner():
    width = shutil.get_terminal_size((80, 24)).columns
    color = sys.stdout.isatty()
    def ink(s, rgb):
        return f'\033[38;2;{rgb[0]};{rgb[1]};{rgb[2]}m{s}\033[0m' if color else s
    lime = (185,255,44)
    violet = (195,110,255)
    lines = ['  '.join(GLYPHS[c][i] for c in 'DOMAININFO') for i in range(5)]
    w = min(width, max(28, len(lines[0])+4))
    def centered(s, rgb):
        print(ink(s.center(w), rgb))
    print(ink('╔'+'═'*(w-2)+'╗', violet) if w>=2 else '')
    centered('P H A N T O M  L A B S', lime)
    if width >= len(lines[0])+4:
        for i,line in enumerate(lines):
            centered(line, [(230,175,255),(195,112,255),(164,74,244),(132,65,220),(110,48,190)][i])
    else:
        centered('D O M A I N I N F O', violet)
    centered('PRIVACY PRISM', (234,220,255))
    centered('◆  PURPLE VENOM  ◆', lime)
    if w >= 36:
        centered('└─◇───┬───◇───┬───◇─┘', violet)
    print(ink('╚'+'═'*(w-2)+'╝', violet) if w>=2 else '')

if __name__ == '__main__':
    render_banner()
