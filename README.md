# LayerCat3D vitrin taslağı

Statik GitHub Pages mağaza vitrini; sipariş, ödeme ve güncel stok Shopier'de kalır. Sitede ikinci bir sepet yoktur. Mevcut ürün medyaları depoda korunmuştur; vitrin 12 Aralık 2026'da LayerCat Shopier mağazasında doğrulanan 10 ürünü gösterir.

## Önizleme
- Python 3 ile `python scripts/build.py` çalıştırın.
- `python -m http.server 8765` çalıştırıp tarayıcıda `http://localhost:8765/` açın.
- Fiyat veya ürün değişikliğinde ürünün Shopier kaydını güncelleyin, sonra `scripts/catalog.json` içindeki vitrin kopyasını eşitleyip sayfaları yeniden üretin. Butonlar her zaman ilgili Shopier ürününe gider. Bu taslak otomatik stok/fiyat senkronizasyonu yapmaz.
- Yılbaşı koleksiyonu geçince ana görsel ve sezon önceliğini değiştirin.
- Yeni dalı yayına almadan önce GitHub Pages kaynak dalını doğrulayın. Tasarım dalını canlı dal ile birleştirmeden karşılaştırın. Alan adı ayarlarını değiştirmeyin.
