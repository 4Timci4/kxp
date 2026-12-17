# Genie durdurma — başkasının genie'si nasıl kesilir (hipotezler)

Soru: koxper başkasının genie'sini durdurabiliyor mu? Haritadaki genie kayıtları
ve oyun mantığı üzerinden olasılık sırasına dizilmiş hipotezler.

## Bilinen kanıtlar (harita)

- `0x97` (WIZ_GENIE — genie otomatik oynatma durumu/ayar/kalan süre paketi)
  - İstemci→sunucu: `KO_FNC_GENIE_START_SEND=0x00B2E7B0` (CUIGenie_Main::MsgSend_GenieStart),
    `KO_FNC_GENIE_STOP_SEND=0x00B32BD0` (MsgSend_GenieStop — durdurma paketi),
    `KO_FNC_GENIE_SAVE_SEND=0x00B2E570` (0x97 0x01 0x03 — ayar kaydı),
    `KO_FNC_GENIE_SYNC_SEND=0x00B2DE90` (durum/kalan süre eşitleme)
  - Sunucu→istemci: `0x97` → `KO_FNC_MSGRECV_GENIE=0x007F8E20` (handler)
- `0x66` (GENIE_SUB — genie alt-durum ve sayaç güncellemesi) → `0x00803190`
- `0x2F` (PARTY — parti/force davet, katılım, ayrılma) → `0x00821620`.
  Bu handler aynı zamanda `KO_OFF_GENIE_ENABLED=0x760` (genie açık bayrağı iddiası)
  kaydının referans fonksiyonu → **parti paketi genie bayrağına dokunuyor**.
- `KO_OFF_GENIE_RUNNING=0x761` (genie motoru aktif mi), `KO_OFF_GENIE_REMAIN_TIME=0x76C`
  (float kalan süre), `KO_OFF_GENIE_PTR=0x578` / `KO_OFF_GENIE_MAIN_PTR=0x57C` /
  `KO_OFF_GENIE_SUB_PTR=0x580` (genie UI nesneleri), `KO_OFF_GENIE_MGR_IN_MAIN=0x3BC`
  (gerçek `CGenie*` motoru).
- Genie durumu diğer istemcilere yayılıyor ("Genie" yazısı isim plakasında) →
  durum sunucu otoritesinde, istemci-only değil (`NOTES-genie-visibility.md`).

## Mantıksal çerçeve — 3 yol var

1. **Sunucu karar verir** (davet/kural): sunucu bir paketi alır ve karşı tarafın
   genie'sini durdurur → istemci sadece sonucu görür.
2. **Karşı istemci karar verir**: sunucu bir paketi iletir (davet), karşı istemcinin
   UI'sı pencere açar ve genie'yi kapatır → en kolay istismar buradadır.
3. **Ortam değişir, genie kendini durdurur**: hedefsiz kalma, ölüm, kaçış vb.

Sunucu tarafında "başkasının state'ini değiştiren" bir opcode olması yetki açığı
(IDOR) gerekir; önce 2 ve 3 test edilir.

## Hipotezler (olasılık sırası)

**H1 — Etkileşim daveti (en güçlü).** Koxp kendi TCP bağlantısından karşı oyuncuya
davet yollar: `0x2F` (parti), `0x30` (takas/EXCHANGE → `0x00820560`), `0x61`
(düello → `0x00ABAC30`). Sunucu iletir; karşı istemci davet penceresini açar ve
genie kesilir. `0x2F` handler'ının `0x760` (genie bayrağı) ile aynı fonksiyon olması
bunun doğrudan işareti. Bu "hack" değil normal paket akışı.
Doğrulama: A genie'deyken B'den davet → A'da genie kapanıyor mu? x64dbg'de
`0x00821620`'ye bp, `0x760`'a write izle.

**H2 — KS / hedefsizlik.** Genie hedef mob'u koxper öldürür veya alır; genie hedef
arar, mob kalmazsa (veya ayarlı süre dolunca) kendini durdurur. "Durdurma" değil,
doğal davranış.

**H3 — Mob lure.** Koxp çevredeki mob'ları genie kullanıcısının üstüne çeker;
karakter ölür → genie kapanır (ölüm genie'yi keser).

**H4 — PK durum etkileri.** Stun/sleep/fear gibi zihin kontrol veya hareket
kesici etkiler genie akışını bozar (hedef kaybı / cast iptali).

**H5 — 0x97 / 0x66 manipülasyonu.** Koxp kendi `0x97` (stop) paketini gönderir →
sunucu paketi gönderen bağlantıya uygular; **yalnız kendi genie'si durur**. Başkasının
state'ini değiştirmek için `0x97` handler'ında (`0x007F8E20`) hedef ID alanı olması
gerekir; paket yapısında böyle bir alan yoksa imkânsız. `0x66`'nın client→server yönü
varsa onun alanları da taranmalı.

**H6 — Yoğunluk/paket baskısı.** Aynı bölgede aşırı paket üretimi sunucunun
broadcast'lerini geciktirir; genie "hedef yok" diye takılır. Dolayırd ve flood ister.

**H7 — Yanlış anlatım.** "Genie'sini durdurdu" denilen şeyin çoğu H1'dir (davet
paketi) veya H2'dir (mob çalma). Ayrı bir "genie stop" hack'i olmayabilir.

## Test planı (2 hesap, aynı sunucu)

1. A: açık alanda genie aç. B: A'ya `0x2F` parti daveti yolla → A'da genie kesildi mi?
2. Tekrar: `0x30` takas teklifi, `0x61` düello daveti.
3. B: A'nın hedeflediği mob'u vur (KS) → genie davranışı (yeni hedef mi, durma mı?).
4. B: etraftaki mob'ları A'ya çek (lure) → ölüm/genie.
5. A istemcisinde `0xA4` (recv tamponu) logu aç, gelen `0x2F/0x30/0x61` paketlerini
   zaman damgasıyla kaydet.
6. x64dbg: A'da `0x00821620`'ye bp; `0x760`/`0x761` write'larını izle.
7. `0x66` send tarafı: `0x00803190`'a xref → client→server yol var mı?
