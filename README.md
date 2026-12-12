# LayerCat3D mağaza vitrini

Statik GitHub Pages vitrini. Site kataloğu 44 tasarımı gösterir; bunlardan 40'ı LayerCat Shopier mağazasındaki eşleşen fiziksel ilanlara bağlanır, 4 eski tasarım satışa kapalı arşiv kaydıdır. Sipariş ve ödeme Shopier'de; özel / toplu işlerin iletişim noktası WhatsApp'tır.

## Kataloğu güncelleme
- Önce Shopier ilanını güncelleyin, sonra `scripts/catalog.json` içindeki fiyat kopyasını ve ürün kodunu eşitleyin. Satışa açık bir tasarımın sayısal Shopier ilan kimliği vardır. Fiyatlar vitrinde referanstır; Shopier sayfası güncel kaynaktır. Otomatik stok ve fiyat senkronizasyonu yoktur.
- `scripts/media.json` her ürüne en az iki farklı görsel bağlar. Öncelik üretici lisanslı görsellere ve eski sitedeki fotoğraflara verildi. İkinci perspektif olmayan ürünlerde ayrı bilgi görseli kullanıldı.
- `python scripts/build.py` komutuyla ana sayfa, ürün detayları ve sitemap oluşturulur.
- Önizlemek için `python -m http.server 8765` çalıştırın ve `http://localhost:8765/` adresini açın.
- Sezon bitince vitrin sırası ve yılbaşı ana görseli güncellenebilir. Alan adı ayarlarını değiştirmeyin. Üretim yayını yalnızca `main` dalından çalışır.
