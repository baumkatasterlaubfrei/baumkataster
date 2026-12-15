import re,sys,os,json,zipfile,shutil
from PIL import Image,ImageDraw
src,out=sys.argv[1],sys.argv[2]
L='/tmp/dl/leaflet/package/dist/'; X='/tmp/dl/xlsx/package/dist/xlsx.mini.min.js'
h=open(src).read()
css=open(L+'leaflet.css').read()
ljs=open(L+'leaflet.js').read().replace('</script','<\\/script')
xjs=open(X).read().replace('</script','<\\/script')
h=h.replace('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">','<style>/* Leaflet 1.9.4 (BSD-2) */\n'+css+'</style>')
h=h.replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>','<script>/* Leaflet 1.9.4 (BSD-2) */\n'+ljs+'</script>\n<script>/* SheetJS 0.18.5 (Apache-2.0) */\n'+xjs+'</script>')
assert 'cdnjs.cloudflare.com/ajax/libs/leaflet' not in h
pwa='<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#2d9274">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Baumkataster">\n'
h=h.replace('<link rel="preconnect"',pwa+'<link rel="preconnect"',1)
shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
open(out+'/index.html','w').write(h)
ICONS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'icons')
for f in ['icon-192.png','icon-512.png','apple-touch-icon.png']: shutil.copy(os.path.join(ICONS,f),out+'/'+f)
json.dump({"name":"LAUBFREI Baumkataster","short_name":"Baumkataster","lang":"de","start_url":"./","scope":"./","display":"standalone","background_color":"#f3f7f5","theme_color":"#2d9274",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"}]},open(out+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(out+'/sw.js','w').write(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sw.js')).read())
z=zipfile.ZipFile(out+'.zip','w',zipfile.ZIP_DEFLATED)
for f in sorted(os.listdir(out)): z.write(out+'/'+f,'baumkataster-app/'+f)
z.close()
print('ok',os.path.getsize(out+'/index.html'))
