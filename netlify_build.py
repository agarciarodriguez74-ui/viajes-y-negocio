import os, pathlib, shutil, re
root=pathlib.Path('.')
out=root/'netlify-public'
out.mkdir(exist_ok=True)
sites={'tardigradoviajero':['viajes.html','negocio.html'],'anadeviaje':['anadeviaje/viajes/index.html','anadeviaje/negocio/index.html'],'nilocrossing':['nilo-viajes.html','nilo-negocio.html']}
site=os.environ.get('SITE_NAME','')
if site not in sites:
    raise SystemExit('Unknown brand: '+site)
shutil.copytree(root/'assets',out/'assets',dirs_exist_ok=True)
for route,source in zip(('viajes','negocio'),sites[site]):
    html=(root/source).read_text(encoding='utf-8')
    html=re.sub(r'(["\x27])(?:\./|\.\./)*assets/',r'\1/assets/',html)
    html=html.replace('href="nilo-viajes.html"','href="/viajes"').replace('href="nilo-negocio.html"','href="/negocio"')
    (out/(route+'.html')).write_text(html,encoding='utf-8')
(out/'_redirects').write_text('/viajes /viajes.html 200!\n/negocio /negocio.html 200!\n/ /viajes.html 200\n',encoding='utf-8')
