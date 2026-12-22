"""Lança o site no domínio oficial: python3 scripts/lancar.py dominio.com.br
Libera o Google, grava o endereço oficial, o card de compartilhamento e o mapa do site."""
import re,sys,json,datetime,pathlib
d=sys.argv[1].strip().lower().removeprefix('https://').strip('/')
if not re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}',d):sys.exit('Domínio inválido: '+d)
u='https://'+d;P=pathlib.Path(__file__).resolve().parent.parent/'public'
for n,c in(('index.html','/'),('privacidade.html','/privacidade')):
    f=P/n;s=f.read_text()
    s,k=re.subn(r'(<!-- lancamento.*?-->).*?(<!-- /lancamento -->)',lambda m:m[1]+f'<link rel="canonical" href="{u}{c}"><meta property="og:url" content="{u}{c}">'+m[2],s,flags=re.S)
    assert k==1,n
    if n=='index.html':
        s=re.sub(r'(og:image" content=")[^"]*',lambda m:m[1]+u+'/og-quote.jpg',s)
        def ld(m):
            j=json.loads(m[2]);j['@graph'][0].update(url=u+'/',logo=u+'/icon-512.png',image=u+'/og-quote.jpg');return m[1]+json.dumps(j,ensure_ascii=False)+m[3]
        s=re.sub(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)',ld,s,flags=re.S)
    f.write_text(s)
h=datetime.date.today().isoformat()
(P/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}{c}</loc><lastmod>{h}</lastmod></url>\n' for c in('/','/privacidade'))+'</urlset>\n')
(P/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {u}/sitemap.xml\n')
print('Pronto para',u)
