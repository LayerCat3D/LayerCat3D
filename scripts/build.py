"""Regenerate the static storefront from the LayerCat catalog."""
from html import escape as e
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent.parent
gallery=json.loads((ROOT/'scripts/media.json').read_text(encoding='utf-8'))
products=json.loads((ROOT/'scripts/catalog.json').read_text(encoding='utf-8'))
videos=json.loads((ROOT/'scripts/videos.json').read_text(encoding='utf-8'))
SITE='https://layercat3d.store'
SHOP='https://www.shopier.com/LayerCat'
CONTACT='https://wa.me/905439287380'
INSTAGRAM='https://www.instagram.com/LayerCat3D/'

def pack(path, contents):
    p=ROOT/path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(contents,encoding='utf-8')

def nav(base):
    return f'''<a class="skip" href="#icerik">Ana içeriğe geç</a>
<header class="site-header">
 <div class="wrap header-row">
  <a class="brand" href="{base}index.html" aria-label="LayerCat3D ana sayfa"><img src="{base}images/logo.jpg" width="46" height="46" alt=""><span>LayerCat<span class="brand-3d">3D</span><small>3D BASKI ATÖLYESİ</small></span></a>
  <nav aria-label="Ana menü"><a href="{base}index.html#yilbasi" data-open-category="Yılbaşı">Yılbaşı</a><a href="{base}index.html#koleksiyon" data-open-category="Tümü">Ürünler</a><a href="{base}index.html#nasil">Nasıl sipariş verilir?</a></nav>
  <a class="head-link" href="{SHOP}">Shopier mağazası <svg class="inline-arrow" aria-hidden="true" viewBox="0 0 20 20"><path d="M5 15 15 5M8 5h7v7"/></svg></a>
 </div>
</header>'''

def footer(base):
    return f'''<footer id="iletisim" class="site-footer"><div class="wrap footer-grid">
 <div><a class="footer-brand" href="{base}index.html">LayerCat3D</a><p>Sipariş üzerine 3D baskı.<br>Küçük hediyeler, kullanışlı tasarımlar.</p></div>
 <div><h2>Alışveriş</h2><a href="{base}index.html#koleksiyon">Ürün kataloğu</a><a href="{base}index.html#sss">Kargo ve iade</a><a href="{SHOP}">Shopier mağazası</a></div>
 <div><h2>İletişim</h2><a href="{CONTACT}">Özel / toplu sipariş için WhatsApp</a><a href="{INSTAGRAM}">Instagram</a></div>
</div><div class="wrap footer-bottom"><span>© LayerCat3D</span><span>Printing Purr-Fection</span></div></footer>'''

def page(base,title,desc,path,image,content,kind='website',script=False):
    return f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}"><link rel="icon" href="{base}images/logo.jpg" type="image/jpeg">
<meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="LayerCat3D"><meta property="og:type" content="{kind}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/{image}">
<link rel="stylesheet" href="{base}style.css">{f'<script src="{base}script.js" defer></script>' if script else ''}
</head><body>{nav(base)}{content}{footer(base)}</body></html>'''

def card(p,base=''):
    slug,title,category,img,price,pid,intro,desc,units=p
    photo=gallery[slug][0]
    price_text=f'{price} TL' if pid else 'Satışa kapalı'
    personal='1' if (category=='Kişiye Özel' or 'kişiye özel' in units.casefold() or slug in {'lc203','lc204','lc205'}) else '0'
    return f'''<article class="card" data-category="{e(category)}" data-personal="{personal}" data-price="{price if price is not None else ''}" data-search="{e(slug+' '+desc+' '+units)}">
 <a class="card-image" href="{base}urun/{slug}/" tabindex="-1" aria-hidden="true"><img src="{base}{photo}" alt="{e(title)}" loading="lazy" width="700" height="875"></a>
 <div class="card-body"><p class="card-kicker">{e(category)}</p><h3><a href="{base}urun/{slug}/">{e(title)}</a></h3>
 <p class="card-intro">{e(intro)}</p><div class="card-bottom"><span class="price{" inactive" if not pid else ""}">{price_text}</span><a aria-label="{e(title)}: ürünü incele" href="{base}urun/{slug}/">İncele <svg class="inline-arrow" aria-hidden="true" viewBox="0 0 20 20"><path d="M5 15 15 5M8 5h7v7"/></svg></a></div></div>
</article>'''

CATEGORY_ORDER = ('Yılbaşı','Sevgililer Günü','Kişiye Özel','Kumbaralar','Masa & Ev','Oyun','Anahtarlık','Çerçeveler')
by_category = {key: [p for p in products if p[2] == key] for key in CATEGORY_ORDER}
assert sum(map(len, by_category.values())) == len(products), 'Unrecognized category'
seasons = by_category['Yılbaşı']
filter_labels = ('Tümü',) + tuple(key for key, rows in by_category.items() if rows)
filter_markup = ''.join(f'<button type="button" aria-pressed="{str(key == "Tümü").lower()}" data-category="{e(key)}">{e(key)}</button>' for key in filter_labels)
category_markup = ''.join(
    f'<section class="category-section" data-catalog-group aria-labelledby="catalog-category-{i}"><h3 id="catalog-category-{i}">{e(key)}</h3><div class="cards">{"".join(card(p) for p in rows)}</div></section>'
    for i, (key, rows) in enumerate(by_category.items()) if rows
)
def season_tile(p, index):
    slug,title,_,_,price,pid,*_=p
    priority = 'fetchpriority="high"' if index==0 else 'loading="lazy"'
    return f'<li><a class="season-tile" href="urun/{slug}/"><span class="season-image"><img src="{e(gallery[slug][0])}" alt="" width="700" height="875" {priority}></span><span class="season-label"><strong>{e(title)}</strong><span>{price} TL</span></span></a></li>'

home=f'''<main id="icerik">
<section class="season-showcase wrap" id="yilbasi" aria-labelledby="season-title">
 <div class="season-heading"><div><p class="eyebrow">SİPARİŞ ÜZERİNE 3D BASKI</p><h1 id="season-title">Yılbaşı koleksiyonu</h1><p class="season-sub">Ağaca, sofraya ve hediye paketlerine küçük bir dokunuş. <a href="#koleksiyon" data-open-category="Tümü">Tüm koleksiyonlara göz at</a>.</p></div>
 <div class="season-controls" hidden aria-label="Yılbaşı vitrinini kaydır"><button type="button" data-season-step="-1" aria-controls="season-track" aria-label="Önceki yılbaşı ürünleri">←</button><button type="button" data-season-step="1" aria-controls="season-track" aria-label="Sonraki yılbaşı ürünleri">→</button></div></div>
 <ul id="season-track" class="season-track" tabindex="0" aria-label="Yılbaşı ürünleri. İlerlemek için sağa veya sola kaydırın.">{"".join(season_tile(p,i) for i,p in enumerate(seasons))}</ul>
</section>
<div class="trust"><div class="wrap trust-row"><span><b>01</b> Siparişe göre üretim</span><span><b>02</b> Seçili ürünlerde kişiselleştirme</span><span><b>03</b> Shopier üzerinden ödeme</span></div></div>
<section id="koleksiyon" class="wrap catalog" aria-labelledby="catalog-title">
 <div class="section-head"><div><p class="eyebrow">LAYERCAT KOLEKSİYONU</p><h2 id="catalog-title">Ürünleri keşfet.</h2></div><p>Güncel fiyat, stok ve kargo bilgisi Shopier’de görünür. Satışa kapalı eski tasarımlar koleksiyonda gösterilir.</p></div>
 <div class="filters" hidden><div class="filter-categories" role="group" aria-label="Kategoriler">
  {filter_markup}
 </div><div class="filter-fields"><label><span class="visually-hidden">Ürün ara</span><input type="search" id="urun-ara" placeholder="Ürün ara…"></label><label><span class="visually-hidden">Fiyata göre sırala</span><select id="sirala"><option value="default">Öne çıkanlar</option><option value="asc">Fiyat: düşükten yükseğe</option><option value="desc">Fiyat: yüksekten düşüğe</option></select></label></div></div>
 <p class="results" id="sonuc" aria-live="polite" hidden></p>{category_markup}
</section>
<section id="nasil" class="process"><div class="wrap process-grid"><div><p class="eyebrow">NASIL SİPARİŞ VERİLİR?</p><h2>Siparişten baskıya.</h2></div><ol>
 <li><strong>Ürünü seç.</strong> <span>Ölçü ve içerik için ürün detayına bak.</span></li>
 <li><strong>Shopier’de tamamla.</strong> <span>Kişiye özel üründe ismi veya metni sipariş alanına yaz.</span></li>
 <li><strong>Biz hazırlayalım.</strong> <span>Ürün sipariş üzerine basılır ve kargoya verilir.</span></li>
 </ol></div></section>
<section id="sss" class="wrap faq"><div><p class="eyebrow">MERAK EDİLENLER</p><h2>Sık sorulanlar.</h2></div><div class="faq-list">
 <details><summary>Kargo ücreti nerede görünür?</summary><p>Güncel kargo ücreti ve sipariş toplamı Shopier sepetinde görünür. Sipariş üzerine üretim yapılır; yılbaşı ürünleri için 31 Aralık’a teslim garantisi yoktur.</p></details>
 <details><summary>İsim veya yazı nasıl eklenir?</summary><p>Kişiye özel ürünlerde ismi veya yazıyı Shopier sipariş ekranındaki özelleştirme alanına yazabilirsin. Ürün sayfasında karakter sınırı belirtilir.</p></details>
 <details><summary>İade veya sipariş desteği için nereye yazabilirim?</summary><p>Sipariş numaranla <a href="{CONTACT}">bize ulaşabilirsin</a>. Satış ve iade koşullarını Shopier sipariş ekranında inceleyebilirsin.</p></details>
 <details><summary>Özel ölçü ya da toplu sipariş alıyor musunuz?</summary><p>İstediğin ölçüyü, adedi ve varsa logoyu konuşmak için <a href="{CONTACT}">WhatsApp’tan yazabilirsin</a>.</p></details>
</div></section>
</main>'''
pack('index.html',page('', 'LayerCat3D | Kişiye Özel 3D Baskı Hediyeler', 'İsimli yılbaşı süsleri, kişiye özel hediyeler ve masa aksesuarları. Sipariş üzerine 3D baskı, Shopier üzerinden alışveriş.', '/', gallery['geyik-yilbasi-susu'][0], home,script=True).replace('href="style.css"', 'href="style.css?v=4"').replace('src="script.js"', 'src="script.js?v=4"'))

for product in products:
    slug,title,cat,img,price,pid,intro,desc,units=product
    path=f'/urun/{slug}/'
    buy=f'{SHOP}/{pid}' if pid else ''
    shots=''.join(f'<a href="../../{src}" aria-label="{e(title)} — görsel {i} büyüt"><img src="../../{src}" alt="{e(title)} — görsel {i}" width="700" height="875" {"fetchpriority=high" if i==1 else "loading=lazy"}></a>' for i,src in enumerate(gallery[slug],1))
    buy_html=(f'<p class="detail-price">{price} TL</p><a class="button primary buy" href="{buy}">Shopier’de satın al <svg class="inline-arrow" aria-hidden="true" viewBox="0 0 20 20"><path d="M5 15 15 5M8 5h7v7"/></svg></a><p class="small-note">Güncel fiyat, stok ve kargo Shopier’de.</p>' if pid else '<p class="archive-note"><strong>Eski koleksiyon</strong><br>Bu tasarım şu anda satışa açık değil.</p>')
    sku_note=f'<div><dt>Ürün kodu</dt><dd>{slug.upper()}</dd></div>' if slug.startswith('lc') else ''
    related=[p for p in products if p[0]!=slug and p[2]==cat and p[5]][:2]
    if not related:
        related=products[3:5]
    deadline='<p class="small-note">31 Aralık’a teslim garantisi yoktur.</p>' if cat=='Yılbaşı' else ''
    assert len(gallery[slug])>=2 and all((ROOT/x).is_file() for x in gallery[slug])
    data={'@context':'https://schema.org','@type':'Product','name':title,'description':desc,'image':f'{SITE}/{gallery[slug][0]}','url':f'{SITE}{path}','brand':{'@type':'Brand','name':'LayerCat3D'}}
    clip=videos.get(slug)
    video_html=''
    if clip:
        src=clip['url']
        assert src.startswith('https://s3.us-east-2.amazonaws.com/static.stlflix.com/') and src.endswith(('.mp4','.webm')), src
        mime='video/mp4' if src.endswith('.mp4') else 'video/webm'
        video_note=e(clip.get('note', 'Baskı rengi ve dokusu değişebilir.'))
        video_html=f"""<section class="product-video" aria-labelledby="product-video-title"><h2 id="product-video-title">Ürün videosu</h2>
 <video controls playsinline preload="none" poster="../../{gallery[slug][0]}" aria-label="{e(title)} tanıtım videosu"><source src="{e(src)}" type="{mime}"></video>
 <p class="small-note">STLFLIX tanıtım videosu. {video_note} <a href="{e(src)}">Videoyu doğrudan aç</a>.</p></section>
"""
    part=f'''<main id="icerik" class="wrap detail">
 <nav class="breadcrumb" aria-label="Sayfa yolu"><a href="../../index.html#koleksiyon">Ürünlere dön</a><span aria-hidden="true">/</span><span>{e(cat)}</span></nav>
 <div class="product-grid"><figure class="product-picture"><div class="product-images">{shots}</div><figcaption>Tasarım görselleri. Renk tonu ve baskı dokusu değişebilir. Büyütmek için görsele tıklayın.</figcaption></figure>
 <section class="product-copy"><p class="eyebrow">{e(cat.upper())}</p><h1>{e(title)}</h1><p class="detail-intro">{e(intro)}</p>{buy_html}{deadline}
 <div class="product-notes"><h2>Ürün bilgisi</h2><p>{e(desc)}</p><dl><div><dt>Paket içeriği</dt><dd>{e(units)}</dd></div><div><dt>Üretim</dt><dd>Sipariş üzerine fiziksel 3D baskı</dd></div>{sku_note}</dl></div>
 </section></div>
{video_html} <section class="related"><h2>Bunlara da göz at.</h2><div class="cards">{''.join(card(p,'../../') for p in related)}</div></section>
 <dialog id="product-image-dialog" class="product-image-dialog" aria-label="Büyük ürün görseli">
  <div class="product-image-dialog-inner"><form method="dialog"><button autofocus type="submit">Kapat <span aria-hidden="true">×</span></button></form><img alt=""></div>
 </dialog>
 <script type="application/ld+json">{json.dumps(data,ensure_ascii=False).replace('<', chr(92)+'u003c')}</script>
</main>'''
    detail = page('../../',f'{title} | LayerCat3D',desc,path,gallery[slug][0],part,'product',script=True)
    detail = detail.replace('"../../style.css"', ('"../../style.css?v=3"' if clip else '"../../style.css?v=2"')).replace('"../../script.js"', '"../../script.js?v=3"')
    pack(Path(path.strip('/'))/'index.html', detail)
pack('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'  <url><loc>{SITE}{path}</loc></url>' for path in ['/']+[f'/urun/{p[0]}/' for p in products])+'\n</urlset>\n')
