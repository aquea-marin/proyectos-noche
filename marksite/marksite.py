#!/usr/bin/env python3
"""marksite - generador de sitio estático desde Markdown (simple).
Creado: 2026-12-04 00:40 CET
Dependencia: markdown (pip install markdown) o usa modo básico.
"""
from __future__ import annotations
import argparse, html, re, shutil
from pathlib import Path

TEMPLATE = """<!doctype html>
<html lang="es"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
body{{font-family:system-ui,-apple-system,sans-serif;max-width:800px;margin:2rem auto;padding:0 1rem;line-height:1.6;background:#111;color:#eee}}
a{{color:#7dcfff}} pre{{background:#1e1e2e;padding:1rem;overflow:auto;border-radius:8px}}
code{{background:#1e1e2e;padding:.1rem .3rem;border-radius:4px}} h1,h2,h3{{color:#c0caf5}}
nav a{{margin-right:1rem}}
</style></head><body>
<nav>{nav}</nav><main>{content}</main>
<footer><hr><small>Generado por marksite</small></footer>
</body></html>"""

def basic_md(text:str)->str:
    lines=text.splitlines(); out=[]; in_code=False
    for ln in lines:
        if ln.startswith('```'):
            in_code = not in_code
            out.append('<pre><code>' if in_code else '</code></pre>'); continue
        if in_code: out.append(html.escape(ln)); continue
        if ln.startswith('# '): out.append(f'<h1>{html.escape(ln[2:])}</h1>')
        elif ln.startswith('## '): out.append(f'<h2>{html.escape(ln[3:])}</h2>')
        elif ln.startswith('### '): out.append(f'<h3>{html.escape(ln[4:])}</h3>')
        elif ln.startswith('- '): out.append(f'<li>{inline(ln[2:])}</li>')
        elif ln.strip()=='' : out.append('')
        else: out.append(f'<p>{inline(ln)}</p>')
    # wrap li groups simply
    html_out='\n'.join(out)
    html_out=re.sub(r'(<li>.*?</li>\n?)+', lambda m: '<ul>'+m.group(0)+'</ul>', html_out, flags=re.S)
    return html_out

def inline(s:str)->str:
    s=html.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s=re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    s=re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    s=re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', s)
    return s

def render_md(text:str)->str:
    try:
        import markdown
        return markdown.markdown(text, extensions=['fenced_code','tables'])
    except Exception:
        return basic_md(text)

def main():
    ap=argparse.ArgumentParser(description='Markdown -> sitio HTML simple')
    ap.add_argument('input', help='carpeta con .md o archivo .md')
    ap.add_argument('-o','--output', default='site', help='carpeta salida')
    args=ap.parse_args()
    inp=Path(args.input); out=Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    files = [inp] if inp.is_file() else sorted(inp.glob('*.md'))
    pages=[]
    for f in files:
        text=f.read_text(encoding='utf-8')
        title=f.stem.replace('-',' ').title()
        m=re.search(r'^#\s+(.+)$', text, re.M)
        if m: title=m.group(1).strip()
        content=render_md(text)
        pages.append((f.stem+'.html', title, content))
    nav=' '.join(f'<a href="{name}">{title}</a>' for name,title,_ in pages)
    for name,title,content in pages:
        (out/name).write_text(TEMPLATE.format(title=html.escape(title), nav=nav, content=content), encoding='utf-8')
    print(f'Generado {len(pages)} página(s) en {out}/')

if __name__=='__main__':
    main()
