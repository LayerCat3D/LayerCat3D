"""Regenerate the static storefront from the LayerCat catalog."""
from html import escape as e
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent.parent
gallery=json.loads((ROOT/'scripts/media.json').read_text(encoding='utf-8'))
products=json.loads((ROOT/'scripts/catalog.json').read_text(encoding='utf-8'))
videos=json.loads((ROOT/'scripts/videos.json').read_text(encoding='utf-8'))
personalization=json.loads((ROOT/'scripts/personalization.json').read_text(encoding='utf-8'))
sources=json.loads((ROOT/'scripts/product-sources.json').read_text(encoding='utf-8'))
new_release=json.loads((ROOT/'scripts/new-release.json').read_text(encoding='utf-8'))
SITE='https://layercat3d.store'
SHOP='https://www.shopier.com/LayerCat'
CONTACT='https://wa.me/905439287380'
INSTAGRAM='https://www.instagram.com/LayerCat3D/'

def pack(path, contents):
    p=ROOT/path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(contents,encoding='utf-8')

def nav(base,home=False):
    shop_cta=f'<a class="head-link head-shop" href="{SHOP}">Shopier</a>'
    if home:
        shop_cta=f'''<div class="shopier-peek">
    <picture class="shopier-peek-art"><source media="(prefers-reduced-motion: reduce)" srcset="{base}images/dekor/shopier-kurabiye-kedisi.png">
     <img id="cookie-cat" src="{base}images/dekor/shopier-kurabiye-kedisi.gif" data-still="{base}images/dekor/shopier-kurabiye-kedisi.png" width="170" height="102" alt="">
    </picture>{shop_cta}<button class="cookie-toggle" type="button" aria-pressed="false" aria-label="Kedi animasyonunu duraklat" aria-controls="cookie-cat" title="Animasyonu duraklat" hidden>Ⅱ</button>
   </div>'''
    return f'''<a class="skip" href="#icerik">Ana içeriğe geç</a>
<header class="site-header">
 <div class="wrap header-row">
  <a class="brand" href="{base}index.html" aria-label="LayerCat3D ana sayfa"><img src="{base}images/logo.jpg" width="46" height="46" alt=""><span>LayerCat<span class="brand-3d">3D</span><small>3D BASKI ATÖLYESİ</small></span></a>
  <nav class="primary-nav" aria-label="Ana menü"><a href="{base}kategori/">Ürünler</a><a href="{base}index.html#nasil">Nasıl sipariş verilir?</a></nav>
  <div class="head-actions">
   {shop_cta}
   <a class="head-link head-instagram" href="{INSTAGRAM}" aria-label="Instagram: @LayerCat3D"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path stroke-linecap="round" d="M17.5 6.6h.01"/></svg>@LayerCat3D</a>
  </div>
 </div>
</header>'''

def footer(base):
    return f'''<footer id="iletisim" class="site-footer"><div class="wrap footer-grid">
 <div><a class="footer-brand" href="{base}index.html">LayerCat3D</a><p>Sipariş üzerine 3D baskı.<br>Küçük hediyeler, kullanışlı tasarımlar.</p></div>
 <div><h2>Alışveriş</h2><a href="{base}kategori/">Ürün kataloğu</a><a href="{base}index.html#sss">Kargo ve iade</a><a href="{SHOP}">Shopier mağazası</a></div>
 <div><h2>İletişim</h2><a href="{CONTACT}">Özel / toplu sipariş için WhatsApp</a><a href="{INSTAGRAM}">Instagram</a></div>
</div><div class="wrap footer-bottom"><span>© LayerCat3D</span><span>Printing Purr-Fection</span></div></footer>'''

def page(base,title,desc,path,image,content,kind='website',script=False,layout=''):
    cookie_assets=f'<link rel="stylesheet" href="{base}cookie.css?v=2"><script src="{base}cookie.js" defer></script>' if layout=='store-home' else ''
    return f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}"><link rel="icon" href="{base}images/logo.jpg" type="image/jpeg">
<meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="LayerCat3D"><meta property="og:type" content="{kind}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/{image}">
<link rel="stylesheet" href="{base}style.css?v=5">{f'<script src="{base}script.js?v=5" defer></script>' if script else ''}{cookie_assets}
</head><body class="{e(layout or kind)}">{nav(base,home=layout=='store-home')}{content}{footer(base)}</body></html>'''

def is_personal(p):
    return p[2]=='Kişiye Özel' or 'kişiye özel' in p[8].casefold()

def card(p,base=''):
    slug,title,category,img,price,pid,intro,desc,units=p
    photo=gallery[slug][0]
    status=new_release.get(slug,{}).get('status')
    price_text=f'{price} TL' if pid else ('Tasarım önizlemesi' if status=='preview' else 'Yakında' if status=='pending' else 'Satışa kapalı')
    personal='1' if is_personal(p) else '0'
    return f'''<article class="card" data-category="{e(category)}" data-personal="{personal}" data-price="{price if price is not None else ''}" data-search="{e(slug+' '+desc+' '+units)}">
 <a class="card-image" href="{base}urun/{slug}/" tabindex="-1" aria-hidden="true"><img src="{base}{photo}" alt="{e(title)}" loading="lazy" width="700" height="875"></a>
 <div class="card-body"><p class="card-kicker">{e(category)}</p><h3><a href="{base}urun/{slug}/">{e(title)}</a></h3>
 <p class="card-intro">{e(intro)}</p><div class="card-bottom"><span class="price{" inactive" if not pid else ""}">{price_text}</span><a aria-label="{e(title)}: ürünü incele" href="{base}urun/{slug}/">İncele <svg class="inline-arrow" aria-hidden="true" viewBox="0 0 20 20"><path d="M5 15 15 5M8 5h7v7"/></svg></a></div></div>
</article>'''

CATEGORIES = {
    'Yılbaşı':'yilbasi',
    'Sevgililer Günü':'sevgililer-gunu',
    'Kişiye Özel':'kisiye-ozel',
    'Kumbaralar':'kumbaralar',
    'Masa & Ev':'masa-ve-ev',
    'Oyun':'oyun',
    'Anahtarlık':'anahtarlik',
    'Çerçeveler':'cerceveler',
}
CATEGORY_BLURBS = {
    'Yılbaşı':'Ağaç süslerinden masa dekoruna, yılbaşı için sipariş üzerine hazırlanan parçalar.',
    'Sevgililer Günü':'Kedili figürler, kalp biçimli kutular ve iki kişilik hediyeler.',
    'Kişiye Özel':'İsmini, baş harfini veya kendi mesajını taşıyan 3D baskı hediyeler.',
    'Kumbaralar':'Hayvan figürlü, dekoratif masaüstü kumbaralar.',
    'Masa & Ev':'Evde ve çalışma masasında kullanılabilecek düzenleyiciler, standlar ve aksesuarlar.',
    'Oyun':'Masaüstü yapbozları, oyun aksesuarları ve ekipman standları.',
    'Anahtarlık':'Çantaya ya da anahtarlara renk katan 3D baskı tasarımlar.',
    'Çerçeveler':'Fotoğraflar ve küçük hatıralar için dekoratif çerçeveler.',
}
CATEGORY_ORDER = tuple(CATEGORIES)
by_category = {key: [p for p in products if p[2] == key] for key in CATEGORY_ORDER}
assert sum(map(len, by_category.values())) == len(products), 'Unrecognized category'
DISPLAY_LIMIT = 6

def collection_rows(key):
    if key == 'Kişiye Özel':
        return [p for p in products if p[5] and is_personal(p)]
    return by_category[key]

def category_url(key,base=''):
    return f'{base}kategori/{CATEGORIES[key]}/'

def more_link(key,base='',extra=''):
    n = len(collection_rows(key))
    return f'<a class="collection-link {extra}" href="{category_url(key,base)}" aria-label="{e(key)}: {n} tasarımın tümünü gör">Tümünü gör<svg class="inline-arrow" aria-hidden="true" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 15 15 5M8 5h7v7"/></svg></a>'

def preview(key, rows):
    existing = [p for p in rows if p[0] not in new_release] or rows
    featured = [p for p in existing if p[5]][:DISPLAY_LIMIT]
    if not featured:
        featured = existing[:DISPLAY_LIMIT]
    tone = 'rose' if key == 'Sevgililer Günü' else 'paper'
    return f"""<section class="collection-preview collection-{tone}" data-home-category="{e(key)}" aria-labelledby="preview-{CATEGORIES[key]}">
 <div class="wrap">
  <div class="collection-heading"><div><p class="eyebrow">KOLEKSİYON <span aria-hidden="true">·</span> {len(rows)} TASARIM</p><h2 id="preview-{CATEGORIES[key]}"><a href="{category_url(key)}">{e(key)}</a></h2></div>{more_link(key)}</div>
  <div class="cards">{"".join(card(p) for p in featured)}</div>
 </div>
</section>"""

seasons = [p for p in by_category['Yılbaşı'] if p[5]][:DISPLAY_LIMIT]
other_previews = ''.join(preview(key,collection_rows(key)) for key in CATEGORY_ORDER if collection_rows(key) and key != 'Yılbaşı')

new_rows=[p for p in products if p[0] in new_release]
new_feature_keys=('panda-pieces','cozy-snuggles-bookend','ghost-on-a-swing','whale-tale-bookmark','steady-bear','brake-time-wall-clock')
new_feature=[p for key in new_feature_keys for p in new_rows if p[0]==key]
new_url='kategori/yeni-tasarimlar/'
new_teaser=f'''<section class="collection-preview collection-rose" id="yeni-tasarimlar" aria-labelledby="new-designs-title"><div class="wrap">
 <div class="collection-heading"><div><p class="eyebrow">ATÖLYEDEN YENİ <span aria-hidden="true">·</span> {len(new_rows)} TASARIM</p><h2 id="new-designs-title"><a href="{new_url}">Yeni gelenler</a></h2></div><a class="collection-link" href="{new_url}" aria-label="Tüm yeni tasarımları gör">Tümünü gör <span aria-hidden="true">↗</span></a></div>
 <p>Masa arkadaşları, kitaplık sürprizleri ve daha fazlası. Fotoğraflarına ve videolarına göz at.</p>
 <div class="cards">{''.join(card(p) for p in new_feature)}</div>
 </div></section>'''

def season_tile(p, index):
    slug,title,_,_,price,pid,*_=p
    priority = 'fetchpriority="high"' if index==0 else 'loading="lazy"'
    return f'<li><a class="season-tile" href="urun/{slug}/"><span class="season-image"><img src="{e(gallery[slug][0])}" alt="" width="700" height="875" {priority}></span><span class="season-label"><strong>{e(title)}</strong><span>{price} TL</span></span></a></li>'

home=f"""<main id="icerik">
<section class="season-showcase" id="yilbasi" data-home-category="Yılbaşı" aria-labelledby="season-title">
 <div class="wrap season-inner">
  <span class="season-edition">LayerCat3D <span class="edition-star" aria-hidden="true"></span> SEZON SEÇKİSİ</span>
  <div class="season-heading"><div><h1 id="season-title"><a href="{category_url('Yılbaşı')}">Yılbaşı <em>koleksiyonu</em></a></h1><p class="season-sub">Ağaca, sofraya ve hediye paketlerine küçük bir dokunuş. Sipariş üzerine 3D baskı.</p></div>
  <div class="season-actions">{more_link('Yılbaşı',extra='collection-link-light')}<div class="season-controls" hidden aria-label="Yılbaşı vitrinini kaydır"><button type="button" data-season-step="-1" aria-controls="season-track" aria-label="Önceki yılbaşı ürünleri">←</button><button type="button" data-season-step="1" aria-controls="season-track" aria-label="Sonraki yılbaşı ürünleri">→</button></div></div></div>
  <ul id="season-track" class="season-track" tabindex="0" aria-label="Yılbaşı seçkisi. İlerlemek için sağa veya sola kaydırın.">{"".join(season_tile(p,i) for i,p in enumerate(seasons))}</ul>
 </div>
</section>
<div class="trust"><div class="wrap trust-row"><span><b>01</b> Siparişe göre üretim</span><span><b>02</b> Seçili ürünlerde kişiselleştirme</span><span><b>03</b> Shopier üzerinden ödeme</span></div></div>
{new_teaser}
<div class="home-directory" id="koleksiyon" aria-label="Koleksiyonlar">{other_previews}</div>
<section id="nasil" class="process"><div class="wrap process-grid"><div><p class="eyebrow">NASIL SİPARİŞ VERİLİR?</p><h2>Siparişten baskıya.</h2></div><ol>
 <li><strong>Ürünü seç.</strong> <span>Ölçü ve içerik için ürün detayına bak.</span></li>
 <li><strong>Shopier’de tamamla.</strong> <span>Kişiye özel üründe ismi veya metni sipariş alanına yaz.</span></li>
 <li><strong>Biz hazırlayalım.</strong> <span>Ürün sipariş üzerine basılır ve kargoya verilir.</span></li>
 </ol>
</div></section>
<section id="sss" class="wrap faq"><div><p class="eyebrow">MERAK EDİLENLER</p><h2>Sık sorulanlar.</h2></div><div class="faq-list">
 <details><summary>Kargo ücreti nerede görünür?</summary><p>Güncel kargo ücreti ve sipariş toplamı Shopier sepetinde görünür. Sipariş üzerine üretim yapılır; yılbaşı ürünleri için 31 Aralık’a teslim garantisi yoktur.</p></details>
 <details><summary>İsim veya yazı nasıl eklenir?</summary><p>Kişiye özel ürünlerde ismi veya yazıyı Shopier sipariş ekranındaki özelleştirme alanına yazabilirsin. Ürün sayfasında karakter sınırı belirtilir.</p></details>
 <details><summary>İade veya sipariş desteği için nereye yazabilirim?</summary><p>Sipariş numaranla <a href="{CONTACT}">bize ulaşabilirsin</a>. Satış ve iade koşullarını Shopier sipariş ekranında inceleyebilirsin.</p></details>
 <details><summary>Özel ölçü ya da toplu sipariş alıyor musunuz?</summary><p>İstediğin ölçüyü, adedi ve varsa logoyu konuşmak için <a href="{CONTACT}">WhatsApp’tan yazabilirsin</a>.</p></details>
</div></section>
</main>"""
pack('index.html',page('', 'LayerCat3D | Kişiye Özel 3D Baskı Hediyeler', 'İsimli yılbaşı süsleri, kişiye özel hediyeler ve masa aksesuarları. Sipariş üzerine 3D baskı, Shopier üzerinden alışveriş.', '/', gallery[seasons[0][0]][0], home,script=True,layout='store-home'))

def catalogue_filters(with_categories):
    buttons = ''
    if with_categories:
        labels = ('Tümü',) + tuple(k for k,rows in by_category.items() if rows)
        buttons = '<div class="filter-categories" role="group" aria-label="Kategoriler">' + ''.join(
            f'<button type="button" aria-pressed="{str(k == "Tümü").lower()}" data-category="{e(k)}">{e(k)}</button>'
            for k in labels
        ) + '</div>'
    return f"""<div class="filters" hidden>{buttons}<div class="filter-fields"><label><span class="visually-hidden">Ürün ara</span><input type="search" id="urun-ara" placeholder="Ürün ara…"></label><label><span class="visually-hidden">Fiyata göre sırala</span><select id="sirala"><option value="default">Öne çıkanlar</option><option value="asc">Fiyat: düşükten yükseğe</option><option value="desc">Fiyat: yüksekten düşüğe</option></select></label></div></div>
 <p class="results" id="sonuc" aria-live="polite" hidden></p>"""

def full_category_section(key,rows,base,heading=True):
    idx=CATEGORIES[key]
    title=f'<div class="collection-heading"><h2 id="catalog-category-{idx}"><a href="{category_url(key,base)}">{e(key)}</a></h2></div>' if heading else ''
    labelled=f' aria-labelledby="catalog-category-{idx}"' if heading else f' aria-label="{e(key)} ürünleri"'
    return f'<section class="category-section" data-catalog-group{labelled}>{title}<div class="cards">{"".join(card(p,base) for p in rows)}</div></section>'

def catalogue_page(base,key=None):
    title=key or 'Tüm ürünler'
    desc=CATEGORY_BLURBS[key] if key else 'Yılbaşı, Sevgililer Günü, kişiye özel hediyeler ve diğer LayerCat3D koleksiyonları.'
    crumb=f'<span aria-hidden="true">/</span><a href="{base}kategori/">Ürünler</a>' if key else ''
    groups=(full_category_section(key,collection_rows(key),base,heading=False) if key else ''.join(full_category_section(k,rows,base) for k,rows in by_category.items() if rows))
    return f"""<main id="icerik" class="wrap catalog collection-page">
 <nav class="breadcrumb" aria-label="Sayfa yolu"><a href="{base}index.html">Ana sayfa</a>{crumb}<span aria-hidden="true">/</span><span aria-current="page">{e(title)}</span></nav>
 <div class="collection-page-intro"><p class="eyebrow">LAYERCAT3D KOLEKSİYONLARI</p><h1>{e(title)}</h1><p>{e(desc)}</p></div>
 <div id="koleksiyon">{catalogue_filters(not key)}{groups}</div>
</main>"""

pack('kategori/index.html',page('../','Tüm Ürünler | LayerCat3D','Tüm LayerCat3D koleksiyonlarını kategoriye göre keşfet.','/kategori/',gallery[seasons[0][0]][0],catalogue_page('../'),script=True,layout='store-catalogue'))
for key, rows in by_category.items():
    if rows:
        url=category_url(key)
        pack(Path(url.strip('/'))/'index.html',page('../../',f'{key} | LayerCat3D',CATEGORY_BLURBS[key],'/'+url,gallery[rows[0][0]][0],catalogue_page('../../',key),script=True,layout='store-catalogue'))

new_groups=''.join(full_category_section(key,[p for p in new_rows if p[2]==key],'../../') for key in CATEGORY_ORDER if any(p[2]==key for p in new_rows))
new_page=f'''<main id="icerik" class="wrap catalog collection-page">
 <nav class="breadcrumb" aria-label="Sayfa yolu"><a href="../../">Ana sayfa</a><span aria-hidden="true">/</span><a href="../">Ürünler</a><span aria-hidden="true">/</span><span aria-current="page">Yeni gelenler</span></nav>
 <div class="collection-page-intro"><p class="eyebrow">ATÖLYEDEN YENİ <span aria-hidden="true">·</span> {len(new_rows)} TASARIM</p><h1>Yeni gelenler</h1><p>STLFLIX seçkimizin fotoğraflarını ve tanıtım videolarını keşfet. Satışa açılan ürünlerin Shopier bağlantısı kendi sayfasında görünür.</p></div>
 <div id="koleksiyon">{catalogue_filters(False)}{new_groups}</div>
 </main>'''
pack(Path(new_url)/'index.html',page('../../','Yeni gelenler | LayerCat3D','Yeni 3D baskı tasarımları, görselleri ve ürün videoları.','/'+new_url,gallery[new_feature[0][0]][0],new_page,script=True))

for product in products:
    slug,title,cat,img,price,pid,intro,desc,units=product
    path=f'/urun/{slug}/'
    buy=f'{SHOP}/{pid}' if pid else ''
    shots=''.join(f'<a href="../../{src}" aria-label="{e(title)} — görsel {i} büyüt"><img src="../../{src}" alt="{e(title)} — görsel {i}" width="700" height="875" {"fetchpriority=high" if i==1 else "loading=lazy"}></a>' for i,src in enumerate(gallery[slug],1))
    buy_html=(f'<p class="detail-price">{price} TL</p><a class="button primary buy" href="{buy}">Shopier’de satın al <svg class="inline-arrow" aria-hidden="true" viewBox="0 0 20 20"><path d="M5 15 15 5M8 5h7v7"/></svg></a><p class="small-note">Güncel fiyat, stok ve kargo Shopier’de.</p>' if pid else '<p class="archive-note"><strong>Eski koleksiyon</strong><br>Bu tasarım şu anda satışa açık değil.</p>')
    if not pid and slug in new_release:
        entry=new_release[slug]
        badge='Tasarım önizlemesi · Satışta değil' if entry['status']=='preview' else 'Yakında'
        buy_html=f'<p class="archive-note"><strong>{e(badge)}</strong><br>{e(entry["note"])}</p>'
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
    source=sources.get(slug)
    instructions=personalization.get(slug)
    how_html=f'<div><dt>Kişiselleştirme</dt><dd>{e(instructions)} Bilgiyi Shopier’deki özel not alanına girin.</dd></div>' if instructions else ''
    credit=(f'<p class="small-note">MakerWorld tasarımı: <a href="{e(source["url"])}">{e(source["title"])}</a>, {e(source["author"])}. Lisans: <a href="{e(source["license_url"])}">{e(source["license"])}</a>. {e(source.get("note",""))}</p>') if source else ''
    caption='Örnek 3D önizleme.' if source else 'Tasarım görselleri.'
    part=f'''<main id="icerik" class="wrap detail">
 <nav class="breadcrumb" aria-label="Sayfa yolu"><a href="../../kategori/">Ürünler</a><span aria-hidden="true">/</span><a href="{category_url(cat,'../../')}">{e(cat)}</a></nav>
 <div class="product-grid"><figure class="product-picture"><div class="product-images">{shots}</div><figcaption>{caption} Renk tonu ve baskı dokusu değişebilir. Büyütmek için görsele tıklayın.</figcaption></figure>
 <section class="product-copy"><p class="eyebrow">{e(cat.upper())}</p><h1>{e(title)}</h1><p class="detail-intro">{e(intro)}</p>{buy_html}{deadline}
 <div class="product-notes"><h2>Ürün bilgisi</h2><p>{e(desc)}</p><dl><div><dt>Paket içeriği</dt><dd>{e(units)}</dd></div><div><dt>Üretim</dt><dd>Sipariş üzerine fiziksel 3D baskı</dd></div>{how_html}{sku_note}</dl>{credit}</div>
 </section></div>
{video_html} <section class="related"><h2>Bunlara da göz at.</h2><div class="cards">{''.join(card(p,'../../') for p in related)}</div></section>
 <dialog id="product-image-dialog" class="product-image-dialog" aria-label="Büyük ürün görseli">
  <div class="product-image-dialog-inner"><form method="dialog"><button autofocus type="submit">Kapat <span aria-hidden="true">×</span></button></form><img alt=""></div>
 </dialog>
 <script type="application/ld+json">{json.dumps(data,ensure_ascii=False).replace('<', chr(92)+'u003c')}</script>
</main>'''
    detail = page('../../',f'{title} | LayerCat3D',desc,path,gallery[slug][0],part,'product',script=True)
    pack(Path(path.strip('/'))/'index.html', detail)
pack('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'  <url><loc>{SITE}{path}</loc></url>' for path in ['/','/kategori/','/'+new_url]+['/'+category_url(k) for k,rows in by_category.items() if rows]+[f'/urun/{p[0]}/' for p in products])+'\n</urlset>\n')
