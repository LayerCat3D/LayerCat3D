'use strict';
const cat=document.getElementById('cookie-cat');
const kittyToggle=document.querySelector('.cookie-toggle');
if(cat && kittyToggle){
  const motion=window.matchMedia('(prefers-reduced-motion: reduce)');
  const running=cat.getAttribute('src');
  kittyToggle.hidden=motion.matches;
  motion.addEventListener('change',event=>{kittyToggle.hidden=event.matches;});
  kittyToggle.addEventListener('click',()=>{
    const paused=kittyToggle.getAttribute('aria-pressed')!=='true';
    cat.src=paused?cat.dataset.still:running;
    kittyToggle.setAttribute('aria-pressed',String(paused));
    const msg=paused?'Kedi animasyonunu oynat':'Kedi animasyonunu duraklat';
    kittyToggle.setAttribute('aria-label',msg);kittyToggle.title=msg;
    kittyToggle.textContent=paused?'▶':'Ⅱ';
  });
}
