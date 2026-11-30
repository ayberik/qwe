# knkcar.com → WordPress + Divi 5 taşıma kiti

knkcar.com (Hostinger Website Builder) sitesinin WordPress + Divi 5'e taşınmasında kullanılan araçlar ve eski sitenin içerik yedeği.

- **Hedef site (geçici adres):** https://frank-lightpink-okapi-62.hostingersite.com
- **WordPress kurulum kimliği (Hostinger):** `31819300`, hesap kullanıcısı `u171213837`
- **Tema:** Divi 5.19.1

## Sayfalar

| Sayfa | Adres | WP ID |
| --- | --- | --- |
| Home (ana sayfa) | `/` | 107 |
| Floor Mats | `/floor-mats/` | 108 |
| Snow Socks | `/snow-socks/` | 109 |
| Bike Racks | `/bike-rack/` | 110 |
| Contact US | `/contact-us/` | 111 |
| Find Your Size (eski Snow Socks Winter yerine) | `/find-your-size/` | 112 |
| Privacy Policy | `/privacy-policy/` | 3 |

Adresler eski siteyle birebir aynı, alan adı geçişinde linkler ve Google sıralaması korunur. Tek istisna eski `/snow-socks-winter/` sayfası: kaldırıldı, yerine `/find-your-size/` geldi. Alan adı bağlanınca `/snow-socks-winter` → `/find-your-size/` için 301 yönlendirmesi kurulacak.

- Tüm iletişim formları **info@knkcar.com** adresine gönderiyor (Divi form ayarı: `email.advanced.receiver`).
- Ana sayfada, ürün kartlarının altında beden bulucu bölümü (`#find-your-size`) var.
- E-posta: WP Mail SMTP, Titan üzerinden gönderiyor. Sunucu `smtp.titan.email:465` (SSL), kullanıcı ve zorunlu gönderen `info@knkcar.com`. Şifre yalnızca WordPress'teki eklenti ekranına girilir, bu depoda yoktur.
- DNS: knkcar.com'a `_dmarc` TXT `v=DMARC1; p=none;` eklendi. Bu yalnızca izleme modu; Titan'ın MX, SPF ve DKIM kayıtları değişmedi.
- Favicon: `plugin/knk-setup/site-icon.png` (K&K logosundan kare kırpım).
- Gizlilik politikası WordPress'in gizlilik sayfası olarak ayarlı, footer'da linki var.
- Temizlik: Elementor ve kullanılmayan temalar silindi. Twenty Twenty-Five, Divi'de bir sorun çıkarsa yedek tema olarak kalıyor.

## Klasörler

- `source-site/`: eski Builder sitesinin yedeği: sayfaların HTML'i, çıkarılan metinler (`page-*.txt`) ve ekran görüntüleri.
- `build/`
  - `structure.json`: eski sitedeki her öğenin konumu ve içeriği.
  - `media-map.json`: eski görsel URL'si → WordPress medya kimliği. 57 görselin hepsi WordPress medya kütüphanesinde.
  - `*.json`: her sayfanın Divi 5 içeriği.
  - `knk.css`: sitenin ortak stili. Görünüm → Özelleştir → Ek CSS'te de duruyor.
- `tools/`
  - `d5.py`: Divi 5 blok yazıcısı (bölüm/satır/sütun/modül).
  - `build_site.py`: sayfaları üretir.
  - `wpmcp.mjs`: sitenin Hostinger AI Assistant MCP uç noktası istemcisi.
  - `create_pages.mjs`: sayfaları oluşturur ya da günceller.
  - `shot.js` / `mshot.js`: masaüstü ve mobil ekran görüntüsü alır.
- `plugin/knk-setup/`: Divi sayfa ayarlarını ve tema seçeneklerini bir kez uygulayan geçici eklenti. Çalıştırıldı ve siteden kaldırıldı.

## Sayfaları yeniden üretmek

```bash
python3 tools/build_site.py
```

```bash
curl -s https://developers.hostinger.com/api/hosting/v1/accounts/u171213837/wordpress/31819300/jwt-token > jwt.json
```

```bash
NODE_USE_ENV_PROXY=1 node tools/create_pages.mjs home floor-mats snow-socks bike-rack contact-us snow-socks-winter
```

Not: Divi Visual Builder'da yapılan elle düzenlemeler, sayfa bu betikle yeniden yüklenirse silinir. Siteyi artık Divi içinden düzenlemek daha doğru olur.
