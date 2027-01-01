// Adds a WhatsApp share button to every hadith on the static pages.
(()=>{const t=document.querySelector('h1').textContent;document.querySelectorAll('article[id^=h]').forEach(x=>{const b=x.querySelector('b'),a=document.createElement('a'),n=b.textContent;
a.className='sh';a.textContent='إرسال بالواتساب';a.target='_blank';a.rel='noopener';a.href='https://wa.me/?text='+encodeURIComponent(t+(n==='بلا رقم'?'':'، '+n)+'\n'+(document.querySelector('link[rel=canonical]')?.href||location.href.split('#')[0])+'#'+x.id);b.after(a)})})();
