import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tags=[]; self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag,dict(attrs)))

class GoodsTests(unittest.TestCase):
    def test_locales_assets_canonical_and_security(self):
        for path,lang in [('goods','zh-CN'),('en/goods','en')]:
            with self.subTest(path=path):
                text=(ROOT/path/'index.html').read_text()
                nodes=Parser(text).tags
                self.assertIn(('html',{'lang':lang}),nodes)
                self.assertTrue(any(t=='link' and a.get('rel')=='canonical' and a.get('href')==f'https://www.geeknexus.ai/{path}/' for t,a in nodes))
                csp=next(a['content'] for t,a in nodes if t=='meta' and a.get('http-equiv')=='Content-Security-Policy')
                for rule in ["default-src 'none'","connect-src 'none'","form-action 'none'","object-src 'none'"]:
                    self.assertIn(rule,csp)
                for t,a in nodes:
                    self.assertNotIn(t,('form','iframe','object'))
                    self.assertFalse(any(k.startswith('on') for k in a))
                    if t=='script': self.assertTrue(a.get('src','').startswith('/'))
                    for k in ('href','src'):
                        u=a.get(k,'')
                        self.assertFalse(u.startswith('javascript:'))
                        if u.startswith('/') and not u.startswith('//'):
                            self.assertTrue((ROOT/urlsplit(u).path.lstrip('/')).exists(),u)
                fields = [a for t,a in nodes if t=='input']
                self.assertEqual(len(fields), 1)
                self.assertEqual(fields[0]['type'], 'search')
                self.assertNotIn('name', fields[0])
                self.assertNotIn('form', fields[0])
                products = [a for t,a in nodes if 'data-product' in a]
                keys = [a['data-product'] for a in products]
                self.assertEqual(keys[:2], ['badge', 'card'])
                self.assertEqual(len(keys), 16)
                self.assertEqual(len(set(keys)), len(keys))
                groups = [a['data-series'] for a in products]
                self.assertEqual([a['data-filter'] for t,a in nodes if 'data-filter' in a],
                                 ['all','collect','daily','tech','special'])
                self.assertEqual([groups.count(key) for key in ('collect','daily','tech','special')],
                                 [5,5,4,2])
                tiles = [a['class'] for t,a in nodes if a.get('class','').startswith('tile ')]
                self.assertCountEqual(tiles, [f'tile col-{x} row-{y}' for x in range(4) for y in range(4)])
                self.assertTrue((ROOT/'goods/assets/bee-series-v1.webp').is_file())
                self.assertEqual(text.count('筹备中' if lang=='zh-CN' else 'In development'), 2)
    def test_safe_client_logic(self):
        js=(ROOT/'goods/goods.mjs').read_text()
        for unsafe in ['innerHTML','eval(', 'fetch(', 'XMLHttpRequest', 'document.write']:
            self.assertNotIn(unsafe,js)
        self.assertIn('textContent',js)
        self.assertIn('showModal()',js)
    def test_sitemap(self):
        tree=ET.parse(ROOT/'sitemap.xml')
        urls=[n.text for n in tree.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
        self.assertIn('https://www.geeknexus.ai/goods/',urls)
        self.assertIn('https://www.geeknexus.ai/en/goods/',urls)

if __name__=='__main__': unittest.main()
