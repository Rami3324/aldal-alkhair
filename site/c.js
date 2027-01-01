// Counts each device once a day. Sends no name, address or page.
(()=>{if(!location.protocol.startsWith('http')||navigator.webdriver)return;
try{const L=localStorage,d=new Date(Date.now()+108e5).toISOString().slice(0,10);if(L.vday===d)return;
let h='';try{h=new URL(document.referrer).hostname}catch{}
const s=!h||h===location.hostname?'direct':/(^|\.)google\./.test(h)?'google':/bing|yahoo|duckduckgo|yandex|ecosia/.test(h)?'search':/whatsapp|(^|\.)t\.co$|(^|\.)x\.com$|twitter|facebook|instagram|youtube|telegram|t\.me$|snapchat|tiktok/.test(h)?'social':'other';
fetch('/api/visitors',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({s,n:!L.vday}),keepalive:true}).then(r=>{if(r.ok)L.vday=d}).catch(()=>{})}catch{}})();
