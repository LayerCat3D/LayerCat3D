'use strict';
const area = document.getElementById('koleksiyon');
if (area) {
  const toolbar = area.querySelector('.filters');
  const list = area.querySelector('.cards');
  const count = area.querySelector('#sonuc');
  const cards = [...list.querySelectorAll('.card')];
  const search = area.querySelector('#urun-ara');
  const sorter = area.querySelector('#sirala');
  const buttons = [...toolbar.querySelectorAll('button[data-category]')];
  const normalize = str => str.toLocaleLowerCase('tr-TR').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i').trim();
  let current = 'Tümü';
  function render() {
    const query = normalize(search.value).split(/\s+/).filter(Boolean);
    const order = sorter.value;
    const sorted = [...cards];
    if (order === 'asc' || order === 'desc') sorted.sort((a,b) => Number(!a.dataset.price)-Number(!b.dataset.price) || (Number(a.dataset.price || 0)-Number(b.dataset.price || 0))*(order==='asc'?1:-1));
    let found = 0;
    for (const card of sorted) {
      const hit = (current === 'Tümü' || card.dataset.category === current || (current === 'Kişiye Özel' && card.dataset.personal === '1')) && query.every(term => normalize(card.textContent + ' ' + card.dataset.search).includes(term));
      card.hidden = !hit;
      if (hit) found++;
      list.append(card);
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
    search.value = '';
    category(link.dataset.openCategory);
  });
  search.addEventListener('input', render);
  sorter.addEventListener('change', render);
  toolbar.hidden = count.hidden = false;
  function seasonFromHash() { if (location.hash === '#yilbasi') category('Yılbaşı'); }
  window.addEventListener('hashchange',seasonFromHash);
  render();
  seasonFromHash();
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
