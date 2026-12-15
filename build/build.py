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
pwa='<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#1d4b2c">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Baumkataster">\n'
h=h.replace('<link rel="preconnect"',pwa+'<link rel="preconnect"',1)
shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
open(out+'/index.html','w').write(h)
def icon(n,path,pad=0):
  im=Image.new('RGBA',(n,n),(29,75,44,255));d=ImageDraw.Draw(im);s=n/512
  d.rectangle([236*s,300*s,276*s,420*s],fill=(120,84,52,255))
  for cx,cy,r in [(256,200,120),(176,250,80),(336,250,80),(256,280,90)]:
    d.ellipse([(cx-r)*s,(cy-r)*s,(cx+r)*s,(cy+r)*s],fill=(124,191,120,255))
  d.ellipse([340*s,330*s,420*s,410*s],fill=(232,89,12,255))
  im.convert('RGB').save(path)
icon(192,out+'/icon-192.png');icon(512,out+'/icon-512.png');icon(180,out+'/apple-touch-icon.png')
json.dump({"name":"Baumkataster","short_name":"Baumkataster","lang":"de","start_url":"./","scope":"./","display":"standalone","background_color":"#f4f2ec","theme_color":"#1d4b2c",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any maskable"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},open(out+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(out+'/sw.js','w').write(open('/tmp/build/sw.js').read())
z=zipfile.ZipFile(out+'.zip','w',zipfile.ZIP_DEFLATED)
for f in sorted(os.listdir(out)): z.write(out+'/'+f,'baumkataster-app/'+f)
z.close()
print('ok',os.path.getsize(out+'/index.html'))
