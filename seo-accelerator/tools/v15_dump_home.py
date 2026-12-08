import sys,os
os.environ['B15_PID']='11360'; os.environ['B15_HOME']='1'
sys.argv=[sys.argv[0],'../mock/v15out/index.html','../handoff_zip/Assets','../wp/auth.cfg']
exec(open('v15lib.py').read())
open('home_src.html','w').write('<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body class="page-id-11360 elementor-page"><div class="elementor elementor-11360">'+HEADER+'<main id="b15home">'+home+CTA+'</main>'+FOOTER+DIALOGS+JS+'</div></body></html>')
open('css_scoped.css','w').write(NEUT+css)
