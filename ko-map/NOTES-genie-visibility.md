# Genie görünürlüğü — düzeltme notu

## Gözlem (canlı, Ritmada)
Genie açıldığında karakterin üzerinde "Genie" yazısı/animasyonu çıkıyor ve
**diğer oyuncular da bunu görüyor**.

## Bunun anlamı
- Genie durumu istemci-only değil: sunucu bu durumu diğer istemcilere de yayıyor.
- Önceki "diğer oyunculara genie durumu yayınlanmıyor" çıkarımı GEÇERSİZ.
- Karşı tarafın istemcisinde `CPlayerOther` (CPlayerBase türevi) üzerinde bir
  genie bayrağı set ediliyor ve isim plakası / üst yazı render'ı bu bayrağa bakıyor.

## Map'te durum
- CPlayerOther üzerinde adı `GENIE` olan bir alan **yok** (tam metin taraması:
  KO_OFF içinde yalnız 8 genie kaydı, hepsi CPlayerMySelf / CGameProcMain / UI).
- `KO_OFF_GENIE_ENABLED=0x760` kaydı şüpheli: aynı adres `KO_OFF_PROCMAIN_STR_760`
  (CGameProcMain+0x760, std::string, 24 byte) olarak da kayıtlı. İki farklı sınıf
  aynı ofseti paylaşıyor — hangisinin gerçek olduğu doğrulanmalı.
  Referans fonksiyon 0x00821620 = CGameProcMain::MsgRecv_PartyOrForce (0x2F).
- 0x97 (0x007F8E20) ve 0x66 (0x00803190) yalnız kendi istemcisinin bayraklarını
  yazıyor; bunlar yayın kanalı değil.

## Aday yayın kanalları (doğrulanacak)
1. 0x29 STATE_CHANGE (0x008684A0) — alt-tür alanı genie state'i taşıyor olabilir.
2. 0x07 USER_INOUT (0x0084B730) — oyuncu sahneye eklenirken gelen durum bayrağı.
3. 0x2F PARTY (0x00821620) — parti üyesi durum baytı (0x760'a dokunuyor).

## Doğrulama adımı (read-only)
Başka bir oyuncu genie açtığında onun CPlayerOther nesnesinde 0x760 / 0x761
değerlerinin 0 -> 1 geçişini izle; geçiş varsa hangi paket geldiği anda olduğunu
paket yakalama ile eşleştir. Ya da 0x29 / 0x07 / 0x2F handler disassembly'sinde
+0x760'a yazan kodu ara.
