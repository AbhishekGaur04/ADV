from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from legal_sections import AREAS
root = Path(__file__).parent / 'dist'
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self, tag, attrs):
        self.links.extend(v for k,v in attrs if k in ('href','src'))
for page in root.glob('*.html'):
    parser=Links()
    parser.feed(page.read_text(encoding='utf-8'))
    for link in parser.links:
        u=urlsplit(link)
        if not u.scheme and u.path:
            assert (root/unquote(u.path).lstrip('/')).exists(), (page,link)
practice=(root/'practice.html').read_text(encoding='utf-8')
consult=(root/'consultation.html').read_text(encoding='utf-8')
assert practice.count('data-category=')==14
assert all(n.replace('&','&amp;') in consult for n,*_ in AREAS)
assert (root/'about.html').read_text(encoding='utf-8').count('class="commitment-card"')==6
assert (root/'resources.html').read_text(encoding='utf-8').count('<dt>')==23
print('PASS: local links/assets, 14 practice areas, consultation options, 6 commitments, 23 reference terms.')
