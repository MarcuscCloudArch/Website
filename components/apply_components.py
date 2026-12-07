from pathlib import Path
import re,json
root=Path(__file__).resolve().parent.parent
components=root/'components'
header=(components/'header.html').read_text(); footer=(components/'footer.html').read_text(); active=json.loads((components/'active-pages.json').read_text())
for name,(target,kind) in active.items():
    p=root/name; t=p.read_text(); h=re.sub(r'\{\{([^}]+)\}\}',lambda m: f' aria-current="{kind}"' if m.group(1)==target else '',header)
    t,n=re.subn(r'<header\b[^>]*>.*?</header>',lambda _:h,t,count=1,flags=re.S); assert n==1,name
    t,n=re.subn(r'<footer\b[^>]*>.*?</footer>',lambda _:footer,t,count=1,flags=re.S); assert n==1,name
    p.write_text(t)
