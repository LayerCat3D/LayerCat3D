'use strict';
const area = document.getElementById('koleksiyon');
if (area?.querySelector('.filters')) {
  const toolbar = area.querySelector('.filters');
  const groups = [...area.querySelectorAll('[data-catalog-group]')].map(section => {
    const list = section.querySelector('.cards');
    return { section, list, cards: [...list.querySelectorAll('.card')] };
  });
  const count = area.querySelector('#sonuc');
  const search = area.querySelector('#urun-ara');
  const sorter = area.querySelector('#sirala');
  const buttons = [...toolbar.querySelectorAll('button[data-category]')];
  const normalize = str => str.toLocaleLowerCase('tr-TR').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i').trim();
  let current = 'Tümü';
  function render() {
    const terms = normalize(search.value).split(/\s+/).filter(Boolean);
    const order = sorter.value;
    let found = 0;
    for (const {section, list, cards} of groups) {
      const sorted = [...cards];
      const priceOrder = order === 'asc' ? 1 : order === 'desc' ? -1 : 0;
      sorted.sort((a,b) => Number(!a.dataset.price)-Number(!b.dataset.price) || (Number(a.dataset.price || 0)-Number(b.dataset.price || 0))*priceOrder);
      let visible = 0;
      for (const card of sorted) {
        const categoryHit = current === 'Tümü' || card.dataset.category === current || (current === 'Kişiye Özel' && card.dataset.personal === '1');
        const hit = categoryHit && terms.every(term => normalize(card.textContent + ' ' + card.dataset.search).includes(term));
        card.hidden = !hit;
        if (hit) visible++;
        list.append(card);
      }
      section.hidden = !visible;
      found += visible;
    }
    count.textContent = found ? found + ' ürün' : 'Ürün bulunamadı. Başka bir sözcük ya da kategori dene.';
  }
  function category(name) {
    current = name;
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.category === name));
    render();
  }
  for (const button of buttons) button.addEventListener('click', () => category(button.dataset.category));
  for (const link of document.querySelectorAll('[data-open-category]')) link.addEventListener('click', () => {
    if (link.hash === '#yilbasi') return;
    search.value = '';
    category(link.dataset.openCategory);
  });
  search.addEventListener('input', render);
  sorter.addEventListener('change', render);
  toolbar.hidden = count.hidden = false;
  render();
}

const seasonTrack = document.getElementById('season-track');
if (seasonTrack) {
  const controls = document.querySelector('.season-controls');
  const previous = controls.querySelector('[data-season-step="-1"]');
  const next = controls.querySelector('[data-season-step="1"]');
  const updateButtons = () => {
    const max = seasonTrack.scrollWidth - seasonTrack.clientWidth;
    previous.disabled = seasonTrack.scrollLeft <= 2;
    next.disabled = seasonTrack.scrollLeft >= max - 2;
  };
  const advance = direction => {
    const first = seasonTrack.children[0];
    const gap = parseFloat(getComputedStyle(seasonTrack).columnGap) || 0;
    seasonTrack.scrollBy({left: direction * (first.getBoundingClientRect().width + gap)});
  };
  previous.addEventListener('click', () => advance(-1));
  next.addEventListener('click', () => advance(1));
  seasonTrack.addEventListener('keydown', event => {
    if (event.target !== seasonTrack) return;
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      advance(event.key === 'ArrowLeft' ? -1 : 1);
    } else if (event.key === 'Home' || event.key === 'End') {
      event.preventDefault();
      seasonTrack.scrollTo({left: event.key === 'Home' ? 0 : seasonTrack.scrollWidth});
    }
  });
  seasonTrack.addEventListener('scroll', updateButtons, {passive: true});
  window.addEventListener('resize', updateButtons, {passive: true});
  controls.hidden = false;
  updateButtons();
}

const galleryDialog = document.querySelector('#product-image-dialog');
if (galleryDialog && typeof galleryDialog.showModal === 'function') {
  const largeImage = galleryDialog.querySelector('img');
  let trigger = null;
  for (const link of document.querySelectorAll('.product-images a')) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.defaultPrevented || event.button !== 0 || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      event.preventDefault();
      trigger = link;
      largeImage.alt = link.querySelector('img').alt;
      largeImage.src = link.href;
      galleryDialog.showModal();
    });
  }
  galleryDialog.addEventListener('click', event => {
    if (event.target === galleryDialog) galleryDialog.close();
  });
  galleryDialog.addEventListener('close', () => {
    if (galleryDialog.open) return;
    largeImage.removeAttribute('src');
    if (trigger) trigger.focus({preventScroll: true});
    trigger = null;
  });
}
