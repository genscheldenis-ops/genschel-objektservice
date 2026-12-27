#!/usr/bin/env python3
"""Create a fully offline, interactive website preview. Do not upload this file."""
from pathlib import Path
import base64, json, re, sys
root=Path(__file__).resolve().parents[1]
public=root/"public"
assets={}
def data_url(src):
    if src not in assets:
        path=public/src.lstrip("/")
        mime="image/png" if path.suffix==".png" else "image/jpeg"
        assets[src]="data:"+mime+";base64,"+base64.b64encode(path.read_bytes()).decode()
    return assets[src]

def transform(s):
    # Preview assets live in one map to prevent duplicating base64 images across pages.
    s=re.sub(r'\s+srcset="[^"]*"', '', s)
    s=re.sub(r'\s+sizes="[^"]*"', '', s)
    s=re.sub(r'<img\s+src="(/assets/[^"]+)"', lambda m:(data_url(m[1]) and '<img data-preview-src="'+m[1]+'"'),s)
    return s

pages={}
titles={}
for f in sorted(public.rglob("*.html")):
    html=f.read_text()
    path="/"+f.relative_to(public).as_posix().removesuffix("index.html")
    title=re.search("<title>(.*?)</title>",html,re.S)[1]
    title=title.replace("&amp;","&")
    titles[path]=title
    m=re.search(r'<main id="main">(.*?)</main>',html,re.S)
    pages[path]=transform(m[1])

home=(public/"index.html").read_text()
home=re.sub(r'<main id="main">.*?</main>',lambda m:"<main id=\"main\">"+pages["/"]+"</main>",home,flags=re.S)
home=home.replace('<link rel="icon" type="image/png" href="/assets/favicon.png">','<link rel="icon" type="image/png" href="'+data_url('/assets/favicon.png')+'">')
home=home.replace('<link rel="stylesheet" href="/assets/styles-v6.css">','<style>'+ (public/"assets/styles-v6.css").read_text() +'</style>')
home=home.replace('<script defer src="/assets/site-v6.js"></script>','')
def js_json(obj):return json.dumps(obj,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
script='<script>'+ (public/"assets/site-v6.js").read_text() +'</script>'
script+='<script>const previewPages='+js_json(pages)+';const previewAssets='+js_json(assets)+';const previewTitles='+js_json(titles)+';'
script+='''
let previewPath="/";
function hydratePhotos(){
 document.querySelectorAll("img[data-preview-src]").forEach(img=>{img.src=previewAssets[img.dataset.previewSrc];});
}
hydratePhotos();
function showPreview(path,hash) {
 if(!previewPages[path])return;
 if(path!==previewPath){
  document.querySelector("#main").innerHTML=previewPages[path];
  previewPath=path;document.title=previewTitles[path];
  document.body.classList.toggle("home-page",path==="/");
  hydratePhotos();window.GenschelSite?.initPage();
 }
 window.GenschelSite?.setMenu(false);
 const target=hash&&document.getElementById(hash.substring(1));
 if(target)target.scrollIntoView({block:"start"});else window.scrollTo({top:0,behavior:"instant"});
}
document.addEventListener("click",e=>{
 const a=e.target.closest("a");if(!a)return;
 const h=a.getAttribute("href");if(h&&h.startsWith("/")){
  e.preventDefault();const [p,f]=h.split("#");
  const fragment=f?"#"+f:"";
  try{history.pushState({path:p,fragment},"","#preview="+encodeURIComponent(p+fragment));}catch(_){}
  showPreview(p,fragment);
 }
});
window.addEventListener("popstate",e=>{
 const info=e.state||{path:"/",fragment:""};showPreview(info.path,info.fragment);
});
if(location.hash.startsWith("#preview=")){
 const [p,f]=decodeURIComponent(location.hash.slice(9)).split("#");
 if(previewPages[p])showPreview(p,f?"#"+f:"");
}
</script>'''
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/"Vorschau.html"
out.write_text(home.replace("</body>",script+"</body>"))
print(f"Offline preview: {len(pages)} pages, {len(assets)} embedded images, {out.stat().st_size:,} bytes")
