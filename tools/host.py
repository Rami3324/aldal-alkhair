import json,re,glob,html
S='/home/claude/site/';H='/home/claude/host/';e=html.escape
ar=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
plain=lambda s:re.sub('[\u064b-\u0652\u0670\u0653]','',s)
D={}
for f in glob.glob(S+'data/*.json'):
  k=f.split('/')[-1][:-5];t=open(f).read();D[k]=json.loads(t)
  open(H+f'data/{k}.js','w').write(f'(window.DATA??={{}})["{k}"]={t};')
s=open(S+'index.html').read()
a=s.index('function load(f,out){');b=s.index('const fail=')
s=s[:a]+'''function load(f){ // script files, so the texts also open from a folder on the computer
  return cache[f]??=new Promise((ok,no)=>{const x=document.createElement('script');x.src='data/'+f+'.js';x.onload=()=>window.DATA?.[f]?ok(window.DATA[f]):no(Error(f));x.onerror=()=>no(Error(f));document.head.append(x)}).catch(e=>{delete cache[f];throw e});
}
'''+s[b:]
s=s.replace('تعذّر تحميل النص. تحقق من الاتصال ثم أعد فتح الصفحة.','تعذّر تحميل النص. تأكد أن مجلد data موجود بجانب ملف index.html بعد فك الضغط.')
a=s.index('function live(){');b=s.index('/* quran */')
s=s[:a]+"""const VID={makkah:'IsJTAdC3-Jw',madinah:''}; // current stream, used when the channel's own live address fails
let yt=null;const ytApi=()=>yt??=new Promise(ok=>{window.onYouTubeIframeAPIReady=()=>ok(window.YT);const x=document.createElement('script');x.src='https://www.youtube.com/iframe_api';document.head.append(x)});
function live(){if($('tv').firstChild)return;
  for(const k in TV){const[n,c,id,u]=TV[k],d=document.createElement('div'),box=document.createElement('div');d.append(box);
    const card=()=>box.replaceChildren(document.querySelector(`#v-home [data-live=${k}]`).cloneNode(true)),picture=()=>{card();const l=box.firstChild;l.href=u;l.target='_blank';l.rel='noopener'};
    const src=[`live_stream?channel=${id}&`,...(VID[k]?[VID[k]+'?']:[])];
    const play=i=>{if(!inPage||i>=src.length)return picture();const f=document.createElement('iframe');f.title='بث مباشر: '+n;f.id='yt-'+k+i;f.referrerPolicy='strict-origin-when-cross-origin';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;
      f.src='https://www.youtube.com/embed/'+src[i]+'enablejsapi=1&playsinline=1&origin='+encodeURIComponent(location.origin);box.replaceChildren(f);
      let done=false;ytApi().then(Y=>f.isConnected&&new Y.Player(f,{events:{onError:()=>{if(!done){done=true;play(i+1)}}}}))};
    play(0);
    d.insertAdjacentHTML('beforeend',`<h2 style="margin-top:12px">${n}</h2><p class="soft">${c}، هيئة الإذاعة والتلفزيون. <a href="${u}" target="_blank" rel="noopener">فتح البث في يوتيوب</a></p>`);$('tv').append(d)}
}

"""+s[b:]
s=s.replace('تأكد أن مجلد data موجود بجانب ملف index.html بعد فك الضغط.','أعد فتح الصفحة، وإن تكرر فالموقع رُفع ناقصًا.')
F='<a href="#sources">المصادر وطريقة النقل</a>'
assert s.count(F)==2-1,s.count(F)
s=s.replace(F,'<nav class="fl"><a href="surah/index.html">صفحات السور</a><a href="bukhari/index.html">كتب البخاري</a><a href="muslim/index.html">كتب مسلم</a><a href="#sources">المصادر</a></nav>')
s=s.replace('footer a{color:#fff}','footer a{color:#fff}footer .fl{flex-wrap:wrap;gap:4px 8px}footer .fl a{color:#fff;text-decoration:underline}')
s=s.replace('</body>','<script src="c.js" defer></script></body>')
open(H+'index.html','w').write(s)
import shutil
for f in('c.js','s.js','og.jpg','visitors.html'):shutil.copy('/home/claude/src/'+f,H+f)
css='''@font-face{font-family:Hafs;src:url(fonts/UthmanicHafs-v-3.0.ttf);font-display:swap}
:root{color-scheme:light dark;--bg:light-dark(#fff,#06191d);--ink:light-dark(#0d2b30,#e6f3f2);--soft:light-dark(#476166,#9dbcbc);--tint:light-dark(#dff0ef,#0e2d33);--line:light-dark(#bcd9d8,#24484e);--rose:light-dark(#b02a55,#ff8fae);--link:light-dark(#0a5f69,#86d5d3)}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.8 "IBM Plex Sans Arabic",Tahoma,sans-serif;overflow-x:clip}
.w{max-width:940px;margin:auto;padding-inline:max(16px,4vw)}header,footer{background:#0a4b53;color:#fff}header .w,footer .w{display:flex;flex-wrap:wrap;gap:4px 20px;align-items:center;padding-block:12px}header a,footer a{color:#fff;padding:6px 0}header a{text-decoration:none}header b{font:600 26px "Reem Kufi",sans-serif}
.top{background:var(--tint);padding-block:24px}h1,h2{font-family:"Reem Kufi","IBM Plex Sans Arabic",sans-serif;line-height:1.3;margin:0}h1{font-size:clamp(28px,5vw,42px)}h2{font-size:26px;margin:36px 0 8px}a{color:var(--link)}.soft{color:var(--soft);margin:6px 0 0}
.q{font:31px/2.15 Hafs,"Noto Naskh Arabic",serif;text-align:justify;margin:24px 0}.q.c{text-align:center;margin-bottom:0}i{font-style:normal;color:var(--rose)}
article{border-bottom:1px solid var(--line);padding:18px 0}article:target{background:var(--tint)}article b{color:var(--rose);font:600 19px "Reem Kufi",sans-serif}article p{font:20px/2.1 "Noto Naskh Arabic",serif;margin:6px 0 0;white-space:pre-line}article .a{font:26px/2.1 Hafs,serif}
.pn{display:flex;justify-content:space-between;gap:16px;padding-block:24px}ul{list-style:none;padding:0;columns:3 230px;column-gap:32px}li{border-bottom:1px solid var(--line);break-inside:avoid;padding:8px 0}li a{text-decoration:none}.sh{display:inline-block;border:1px solid var(--line);border-radius:8px;padding:6px 14px;font-size:15px;text-decoration:none;background:var(--bg)}article .sh{float:left}article p{clear:both}article:target{scroll-margin-top:16px}.q span:target{background:var(--tint);border-radius:8px}'''
open(H+'pages.css','w').write(css)
from urllib.parse import quote
wa=lambda h,p:f'<p style="margin:14px 0 0"><a class="sh" target="_blank" rel="noopener" href="https://wa.me/?text={quote(h+chr(10)+"https://aldal-alkhair.netlify.app/"+p[:-5])}">إرسال السورة بالواتساب</a></p>'
def page(path,title,desc,h1,sub,body,app):
  open(H+path,'w').write(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Noto+Naskh+Arabic&family=Reem+Kufi:wght@600&display=swap"><link rel="stylesheet" href="../pages.css"></head><body>
<header><div class="w"><b><a href="../index.html">الدال على الخير</a></b><a href="../surah/index.html">القرآن</a><a href="../bukhari/index.html">البخاري</a><a href="../muslim/index.html">مسلم</a><a href="../index.html#fatwa">الفتاوى</a><a href="../index.html#live">البث المباشر</a></div></header>
<main><div class="top"><div class="w"><h1>{e(h1)}</h1><p class="soft">{sub} <a href="../index.html#{app}">افتحها في صفحة البحث</a></p>{wa(h1,path) if path[:2]=="su" and "index" not in path else ""}</div></div><div class="w">{body}</div></main>
<footer><div class="w"><span>الدال على الخير: أعدّه فاعل خير. موقع مستقل ينقل ولا يفتي.</span><a href="../index.html#sources">المصادر</a></div></footer><script src="../c.js" defer></script>{'<script src="../s.js" defer></script>' if path[0] in "bm" and "index" not in path else ""}</body></html>''')
nav=lambda p,n:'<div class="pn">'+(f'<a href="{p[0]}.html">السابق: {e(p[1])}</a>' if p else '<span></span>')+(f'<a href="{n[0]}.html">التالي: {e(n[1])}</a>' if n else '')+'</div>'
Q=D['quran'];M={x['id']:x['t'] for x in D['muyassar']};bs=Q[0]['a'][0][0]
for i,x in enumerate(Q):
  n=x['n'];nm=plain(x['name']);A=x['a']
  t=''.join(f'<span id="a{j}">{e(v[0])}&nbsp;<i>\u06dd{ar(j)}</i></span> ' for j,v in enumerate(A,1))
  body=(f'<p class="q c">{e(bs)}</p>' if x['b'] and n!=1 else '')+f'<div class="q">{t}</div><h2>التفسير الميسر</h2>'
  for b,z,tx in M[n]:
    body+=f'<article><b>{"الآية "+ar(b) if b==z else f"الآيات {ar(b)} إلى {ar(z)}"}</b><p class="a">'+' '.join(e(A[j-1][0])+f'&nbsp;<i>\u06dd{ar(j)}</i>' for j in range(b,z+1))+f'</p><p>{e(tx)}</p></article>'
  g=lambda k:(Q[k]['n'],'سورة '+plain(Q[k]['name'])) if 0<=k<114 else None
  page(f'surah/{n}.html',f'سورة {nm} مكتوبة كاملة مع التفسير الميسر | الدال على الخير',f'سورة {nm} كاملة بالرسم العثماني من نص مجمع الملك فهد، وعدد آياتها {ar(len(A))}، مع التفسير الميسر.','سورة '+nm,f'عدد آياتها {ar(len(A))}، تبدأ من صفحة {ar(A[0][2])} في المصحف.',body+nav(g(i-1),g(i+1)),f'quran-{n}')
page('surah/index.html','سور القرآن الكريم كاملة مع التفسير | الدال على الخير','فهرس سور القرآن الكريم الـ١١٤، كل سورة في صفحة مع التفسير الميسر.','سور القرآن الكريم','كل سورة في صفحة مستقلة مع التفسير الميسر.','<ul>'+''.join(f'<li><a href="{x["n"]}.html">{ar(x["n"])}. {e(plain(x["name"]))}</a></li>' for x in Q)+'</ul>','quran')
for k,t in(('bukhari','صحيح البخاري'),('muslim','صحيح مسلم')):
  R=sum((D[f'{k}-{p}'] for p in(1,2,3,4)),[])
  for i,x in enumerate(R):
    body=''.join(f'<article id="h{j}"><b>{"حديث "+ar(h[0]) if h[0] else "بلا رقم"}</b><p>{e(h[1])}</p></article>' for j,h in enumerate(x['h']))
    g=lambda j:(R[j]['id'],R[j]['name']) if 0<=j<len(R) else None
    page(f'{k}/{x["id"]}.html',f'{x["name"]} من {t} | الدال على الخير',f'{x["name"]} من {t} كاملًا بالأسانيد وأرقام الأحاديث.',f'{t}، {x["name"]}',f'عدد الروايات: {ar(len(x["h"]))}.',body+nav(g(i-1),g(i+1)),f'{k}-{x["id"]}')
  page(f'{k}/index.html',f'{t} كاملًا | الدال على الخير',f'فهرس كتب {t}، كل كتاب في صفحة مستقلة.',t,'كل كتاب في صفحة مستقلة.','<ul>'+''.join(f'<li><a href="{x["id"]}.html">{e(x["name"])}</a></li>' for x in R)+'</ul>',k)
open(H+'robots.txt','w').write('User-agent: *\nAllow: /\n')
open(H+'README.txt','w').write('''موقع «الدال على الخير»

للتجربة على جهازك: فك الضغط أولًا، ثم افتح index.html. لا تفتحه من داخل الملف المضغوط.
للنشر: اسحب المجلد كله (وليس ملف index.html وحده) إلى الاستضافة. عدد الملفات ٢٩٠.
البث المباشر يفتح في يوتيوب من جهازك، ويظهر داخل الصفحة بعد الرفع على استضافة.
لا تعدّل ملفات مجلد data، ففيها نصوص القرآن والحديث والتفسير.
''')
# search engine files for the final address
import os
BASE='https://aldal-alkhair.netlify.app';TOKEN=os.environ.get('GTOKEN','')
urls=[]
for f in ['index.html']+[f'{d}/index.html' for d in('surah','bukhari','muslim')]+[f'surah/{n}.html' for n in range(1,115)]+[f'{k}/{x[0]}.html' for k in('bukhari','muslim') for x in json.load(open('/home/claude/src/hidx.json'))[k]]:
  u=BASE+'/'+(f[:-10] if f.endswith('index.html') else f[:-5]);urls.append(u)
  t=open(H+f).read();add=f'<link rel="canonical" href="{u}">'
  if f=='index.html' and TOKEN: add+=f'<meta name="google-site-verification" content="{e(TOKEN)}">'
  T=re.search('<title>(.*?)</title>',t)[1];d=re.search('<meta name="description" content="(.*?)"',t)[1]
  add+=f'<meta property="og:type" content="website"><meta property="og:locale" content="ar_SA"><meta property="og:site_name" content="الدال على الخير"><meta property="og:title" content="{T}"><meta property="og:description" content="{d}"><meta property="og:url" content="{u}"><meta property="og:image" content="{BASE}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
  i=t.index('</title>')+8;open(H+f,'w').write(t[:i]+add+t[i:])
open(H+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{u}</loc></url>' for u in urls)+'\n</urlset>\n')
open(H+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
print(len(urls),'urls')
K=open('/home/claude/src/indexnow.key').read().strip();open(H+K+'.txt','w').write(K) # proves ownership to Bing and other IndexNow engines
