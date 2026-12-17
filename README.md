# Knight Online 2640 — Offset Map & Koxp Çalışma Alanı

Bu klasör, Knight Online 2640 istemcisine ait offset/opcode/fonksiyon haritasını
(`ko-2640-offsets.txt`) parçalayıp aranabilir hale getiren araçlar ve oturum
boyunca çıkarılan bulguları içerir. Yeni bir oturumda bu dosyayı oku → kaldığın
yerden devam et.

## Klasör yapısı

```
ko-2640-offsets.txt        Kaynak map. 611 KB / 2814 satır / 2501 girdi.
Skill_Magic_Main_us.csv    Skill tablosu CSV dökümü (3889 satır, git dışı) — bkz. NOTES-skill-table-csv.md
.clinerules/rules.md       Asistan çalışma kuralları.
README.md                  Bu dosya.
ko-map/
  KO_PTR.txt               Global pointer'lar (0x0112xxxx) — 221 girdi
  KO_OFF.txt               Sınıf içi offset'ler — 892 girdi
  KO_VFT.txt               Vtable adresleri — 814 girdi
  KO_FNC.txt               Fonksiyon adresleri — 370 girdi
  KO_OPC.txt               Opcode → handler eşlemesi — 135 girdi
  KO_X3.txt / KO_MISC.txt / STRUCT.txt
  index.tsv / index.json   Satır, kategori, key, value, yorum
  chunks/*_NN.txt          40 KB altı okunabilir parçalar
  NOTES-genie-visibility.md     Genie görünürlük düzeltmesi
  NOTES-genie-stop.md           Başkasının genie'sini durdurma hipotezleri + test planı
  NOTES-skill-weapon.md         Skill tablosunda silah alanı yok
  NOTES-multi-skill.md          Çoklu skill / okçu kombo (Cast/Flying/Effect)
  NOTES-skill-list-rogue.md     Koxp skill listesi (ad → sayı) + notlar
  NOTES-skill-table-csv.md      Skill_Magic_Main_us.csv çözümlemesi (birimler, suffix eşleşmesi, okçu ağacı)
tools/
  build_index.py           Map'i değiştirince indeksi yeniden kurar
  q.py                     Hedefli arama CLI'ı (context tasarrufu)
```

## Hızlı başlangıç

```powershell
# Map'i güncellediysen önce indeksi kur
python tools\build_index.py

# Sorgular (600 KB dosyayı asla doğrudan okuma, q.py kullan)
python tools\q.py genie                      # tüm alanlarda kelime
python tools\q.py --cat KO_OFF 0x7BC         # kategori filtresi
python tools\q.py --prefix KO_FNC_MSGRECV_   # key ön eki
python tools\q.py --key MAGIC --full         # tam yorum
python tools\q.py --cat KO_OPC --value-only  # sadece key=value
python tools\q.py --limit 100 genie --full   # limit artır
```

Çıktı formatı: `[KATEGORİ] KEY=VALUE` + alt satırda yorum (varsayılan 180 karakter).

## Map formatı

`KEY=value ; [2640 DÜZELTİLDİ|DOĞRULANDI|YENİ - DOĞRULANDI] (sıra) tip (fonksiyon) — açıklama`

Kategoriler: `KO_PTR_` global işaretçi, `KO_OFF_` sınıf alanı, `KO_VFT_` vtable,
`KO_FNC_` fonksiyon, `KO_OPC_` opcode, `KO_X3_`/`KO_SND_`/`KO_KEY_`/`KO_RCV_`/
`KO_UPDATE_` çeşitli, `PARTY_`/`MEMBER_OFF_` struct.

## Ana işaretçiler (KO_PTR)

| Ad | Adres | Sınıf |
|---|---|---|
| `KO_PTR_MGR` | `0x01129A8C` | CGameProcMain* (s_pProcMain) — boyut 0xD58 |
| `KO_PTR_CHR` | `0x011299D0` | CPlayerMySelf* — boyut 0x11E8 |
| `KO_PTR_OTHER_MGR` | `0x011299DC` | CPlayerOtherMgr* |
| `KO_PTR_WORLD_MGR` | `0x011299CC` | CN3WorldManager* |
| `KO_PTR_PKT` | `0x01129AA4` | CAPISocket* |
| `KO_PTR_DLG` | `0x01129A7C` | CUIManager* (boyut 0x130) |
| `KO_PTR_LOCAL_INPUT` | `0x01129AAC` | CLocalInput* (boyut 0xE88) |
| `KO_PTR_ENG_INSTANCE` | `0x01129180` | CGameEng* |
| `KO_PTR_ENC_KEY` | `0x01222240` | paket şifreleme anahtarı |
| `KO_PTR_ENC_ENABLED` | `0x0112A880` | şifreleme açık mı |
| `KO_PTR_LAST_RECV_OPCODE` | `0x011299F0` | son alınan opcode |

## Opcode seçkini (tam liste: KO_OPC.txt)

| Opcode | Ad | Not |
|---|---|---|
| `0x06` | MOVE | hareket |
| `0x07` | USER_INOUT | görüş alanına giren/çıkan oyuncu |
| `0x08` | ATTACK | saldırı |
| `0x09` | ROTATE | dönüş |
| `0x0E` | MYINFO | kendi bilgilerin |
| `0x1F` | ITEM_MOVE | eşya taşıma / kuşanma |
| `0x29` | STATE_CHANGE | otur/kalk/invis/boyut |
| `0x2F` | PARTY | parti davet/durum |
| `0x31` | MAGIC_PROCESS | **skill/büyü kullanımı ve sonucu** |
| `0x66` | GENIE_SUB | genie alt-durum/sayaç |
| `0x97` | GENIE | genie başlat/durdur/ayar/kalan süre |
| `0xA0` | X3_HEARTBEAT | heartbeat |
| `0xF3`/`0xF4` | LOGIN_SERVER_LIST / SERVER_REQ | giriş |
| `0xFA` | OTP_VERSION | sürüm/OTP doğrulama |

## Kritik fonksiyonlar

| Ad | Adres | Not |
|---|---|---|
| `KO_FNC_MSGRECV_MAGIC_PROCESS` | `0x0081F6D0` | 0x31 handler |
| `KO_FNC_MAGIC_CAST` | `0x008953E0` | CMagicSkillMng::CastMagic(targetID, pSkill) |
| `KO_FNC_MAGIC_SEND_PKT` | `0x0089B540` | MsgSend_MagicProcess → 0x31 |
| `KO_FNC_MSGRECV_GENIE` | `0x007F8E20` | 0x97 handler |
| `KO_FNC_MSGRECV_GENIE_SUB` | `0x00803190` | 0x66 handler |
| `KO_FNC_GENIE_START_SEND` | `0x00B2E7B0` | 0x97 start gönderimi |
| `KO_FNC_GENIE_STOP_SEND` | `0x00B32BD0` | 0x97 stop |
| `KO_FNC_GENIE_SAVE_SEND` | `0x00B2E570` | 0x97 0x01 0x03 ayar kaydı |
| `KO_FNC_GENIE_SYNC_SEND` | `0x00B2DE90` | 0x97 sync |
| `KO_FNC_MSGRECV_STATE_CHANGE` | `0x008684A0` | 0x29 handler |
| `KO_FNC_MSGRECV_USER_INOUT` | `0x0084B730` | 0x07 handler |
| `KO_FNC_MSG_RECV_PARTY` | `0x00821620` | 0x2F handler |
| `KO_FNC_SEND_PACKET_CHECK` | `0x00707AC0` | CAPISocket::PacketSendCheck |

## Sık kullanılan offset'ler

**CPlayerMySelf (`KO_PTR_CHR`)**

| Ad | Ofset | Not |
|---|---|---|
| `KO_OFF_STATE` | `0x134` | animasyon durumu (idle/walk/attack/sit/dead) |
| `KO_OFF_SPEED_ANTITAMPER` | `0x168` | hız doğrulama çarpanı |
| `KO_OFF_GENIE_ENABLED` | `0x760` | genie açık bayrağı (**şüpheli, aşağıya bak**) |
| `KO_OFF_GENIE_RUNNING` | `0x761` | genie çalışıyor |
| `KO_OFF_GENIE_REMAIN_TIME` | `0x76C` | float kalan süre |
| `KO_OFF_MOVE_SPEED` | `0x11D8` | yürüme hızı çarpanı |
| `KO_OFF_CASTING_SKILL_ID` | `0x1170` | cast edilen skill ID (-1 yok) |

**CMagicSkillMng (`[KO_PTR_CHR+0x4A8]`)**

| Ad | Ofset | Not |
|---|---|---|
| `KO_OFF_MAGIC_TARGET_ID` | `0x50` | hedef varlık ID |
| `KO_OFF_MAGIC_RECAST_MAP` | `0x70` | cooldown map (eleman `+0xA0` = float kalan süre) |
| `KO_OFF_MAGIC_NONCAST_MAP` | `0x78` | pasif/aktif durum haritası |
| `KO_OFF_MAGIC_GLOBAL_DELAY` | `0x1D0` | global bekleme sayacı |

**CAPISocket (`KO_PTR_PKT`, boyut 0x150)**: `+0x14` SOCKET, `+0xA0` bağlı mı, `+0xA4` recv buf,
`+0xB8` send buf (256 KB tamponlar).

**CGameProcMain (`KO_PTR_MGR`)**: `+0x4A8` MagicSkillMng, `+0x57C` CUIGenie_Main,
`+0x580` CUIGenie_Sub, `+0x578` CUIAngerSkillGage, `+0x374/0x378` parti listesi/sayısı,
`+0x24C` CUIPartyOrForce, `+0x228` CUIMessageWnd, `+0x220` CUIChat, `+0x218` CUIInventory.

## Skill sistemi

**Tablo dosyaları:** `Data\skill_magic_main_us.tbl` (satır **0xD0**, global
`KO_PTR_TBL_SKILL=0x011299BC`), alt tablolar `Skill_Magic_1..9.tbl`
(`[[KO_PTR_MGR]+0x4A8]+0x24..0x44`) — Tip sırasıyla: 1 melee, 2 okçu, 3 büyü,
4 buff/debuff, 5 durum temizleme, 6 dönüşüm, 7 zihin kontrolü, 8 teleport/summon,
9 invis/detect.

**`__TABLE_UPC_SKILL` alanları (skill tablosu):**
`+0x00` dwID, `+0x04` szEngName, `+0x1C` szName, `+0x34` szDesc,
`+0x4C/0x54` anim ID'leri, `+0x58/0x60` FX ID'leri, `+0x70` dwMoral,
`+0x74` iNeedLevel, `+0x78` iNeedSkillPoint, `+0x7C` iExhaustHP, `+0x80` iExhaustMSP,
`+0x88` dwNeedItem, `+0x8C` iCastTime, `+0x90` iReCastTime (cooldown, 1/10 sn),
`+0x9C` byTarget, `+0xA0` dw1stTableType, `+0xA4` dw2ndTableType, `+0xA8` iValidDist.
Tip-1 (melee): `+0x04` iHitType, `+0x08` iHitRate, `+0x0C` iHit (hasar %).
Tip-2 (okçu): `+0x10` iAddDist, `NEED_ARROW` (ok tüketimi).
Tip-3: radius/angle/first dmg/time dmg/duration. Tip-4: buff tipi/radius/süre.

**Önemli yokluk:** skill tablosunda **silah türü alanı yok**. İstemcide "bow takılı
→ melee skill blok" veri kapısı yok; karar sunucuda (Tip-1 doğrulaması).
Ayrıntı: `ko-map/NOTES-skill-weapon.md`.

**Skill akışı:** `CastMagic` → `MsgSend_MagicProcess` → 0x31 → sunucu → 0x31 →
`MsgRecv_MagicProcess` (alt-tipler: Cast / Flying / Effect).

**CSV dökümü:** `Skill_Magic_Main_us.csv` (3889 satır) aynı tablonun okunabilir hali —
çözümleme `ko-map/NOTES-skill-table-csv.md`'de. Özet:
- `iCastTime` **0.1 sn** biriminde (13 = 1.3 sn, 15 = 1.5 sn, **0 = Cast alt-tipi yok**).
- `iReCastTime` **0.1 sn** (600 = 60 sn). 3lü (107515) ve 5li (107555) için 0 → tabloda
  cooldown yok (gözlemle uyumlu).
- `iFlyingFX` dolu ise (okçu: 532/592/10110/10116/10203/10204) Flying alt-tipi beklenir;
  melee ve 108575 Blow Arrow'da 0 → doğal Effect-only.
- 3 haneli koxp sayısı = `dwID % 1000`; sınıflar arası çakışabilir (500 = 105500 Hash / 107500 Through Shot).

## Skill hızı deneme tasarımı (henüz uygulanmadı)

Amaç: sunucunun kabul ettiği minimum skill aralığını ölçmek.

1. Bir kez skill bas, 0x31 paketini yakala → şablon: skill ID, hedef ID, alt-tip.
2. İç yolda `KO_OFF_MAGIC_RECAST_MAP` düğümünün kalan süresi (`+0xA0`) ve
   `KO_OFF_MAGIC_GLOBAL_DELAY` sıfırlanır, `CastMagic`/`MsgSend_MagicProcess`
   zamanlayıcıyla çağrılır.
3. Log satırı: `t_gönderim | aralık | skill_id | hedef | yanıt geldi mi | alt-tip | mesaj`.
4. Ret sessiz olabilir — yanıt gelmemesi de veri. `KO_OFF_MSGOUTPUT_PTR=0x228`
   penceresine düşen sistem mesajını da izle.
5. Tarama: 50 ms adımlarla 50..1000 ms tek geçiş → sınır etrafında 10 ms ince tarama.
6. Not: Windows `Sleep` ~15 ms; altı için `timeBeginPeriod(1)` + QPC spin.

Harici alternatif: mitmproxy ile 0x31 yakala, aynı bayt dizisini aralıklarla replay et.

## Genie bulguları (özet)

- Nesne zinciri: `CGenie* = [[KO_PTR_MGR+0x57C]+0x3BC]` (vftable `0x0102C460`)
- UI: `CUIGenie_Main` `[+0x57C]` (vft `0x0103B6F8`), `CUIGenie_Sub` `[+0x580]` (vft `0x0103B92C`)
- Gönderim (0x97): start `0x00B2E7B0`, stop `0x00B32BD0`, save `0x00B2E570`, sync `0x00B2DE90`
- Alım: 0x97 → `0x007F8E20`, 0x66 → `0x00803190`
- Karakter alanları: `+0x760` enabled, `+0x761` running, `+0x76C` float kalan süre
- **Görünürlük düzeltmesi:** Genie açılınca karakter üstünde "Genie" yazısı çıkıyor ve
  **diğer oyuncular da görüyor** → sunucu bu durumu yayıyor. Yani önceki "client-only,
  yayınlanmıyor" çıkarımı geçersiz. CPlayerOther üzerinde adı GENIE olan alan map'te yok.
  `KO_OFF_GENIE_ENABLED=0x760` kaydı `KO_OFF_PROCMAIN_STR_760` (CGameProcMain+0x760
  std::string 24 byte) ile çakışıyor — doğrulanmalı.
  Aday yayın kanalları: 0x29 STATE_CHANGE, 0x07 USER_INOUT, 0x2F PARTY (0x00821620
  0x760'a dokunuyor). Ayrıntı: `ko-map/NOTES-genie-visibility.md`.
- **Başkasının genie'sini durdurma:** 3 yol — (a) sunucu kararı, (b) karşı istemci
  kararı, (c) ortam (hedefsizlik/ölüm). En güçlü hipotez: davet paketi (`0x2F` parti /
  `0x30` takas / `0x61` düello) karşı tarafta genie'yi kapatır; `0x00821620` (0x2F
  handler) zaten `0x760` (genie bayrağı iddiası) ile aynı fonksiyon. Sonra KS/hedefsizlik,
  mob lure, PK etkileri. `0x97` stop paketi yalnız gönderen bağlantıya uygulanır.
  Ayrıntı + test planı: `ko-map/NOTES-genie-stop.md`.

## Çoklu skill / okçu kombo (özet)

- 0x31 alt-tipleri: **Cast → Flying → Effect**. Melee (Tip-1): sadece Effect.
  Okçu: Cast+Flying+Effect; mage/priest: Cast+Effect.
- Legal akış: hedef seç → skill bas → animasyon → ~0.7 sn sonra ok çıkar →
  çarpınca damage. Koxp akışı: **Cast/Flying atlanır, sadece Effect (damage) paketi**.
  Sunucu "Cast gelmiş mi" diye bakmıyor.
- İstemci kilidi `KO_OFF_CASTING_SKILL_ID=0x1170` + `KO_OFF_MAGIC_GLOBAL_DELAY=0x1D0`
  sadece `CastMagic` yolunu kullanırsan devreye girer; paket elle basılırsa bekleme yok.
- Gözlem: 5li→(anim iptali)→3lü kabul; 5li→5li ret (aynı skill ID penceresi).
  Koxp 5li+3lü'yü 1 ms arayla atıyor → farklı skill'ler arası sunucu süre kuralı yok.
- Piyasa seçenekleri: **Çiftli Ok** (3lü/5li + tekli, başlangıç paketi var) /
  **Ultra Çiftli Ok** (iki tekli, başlangıç paketi yok = Effect-only).
- Ölçüm matrisi: `A→A`, `A→B`, `A→B→A`, `A→A (hedef farklı)` — pencere skill'e mi,
  (skill, hedef) çiftine mi bağlı. Detay: `ko-map/NOTES-multi-skill.md`.

## Bilinen sınırlar

- Sunucu kodu/binary'si elde yok → sunucu doğrulama kuralları, rate-limit ve log/flag
  davranışı istemci map'inden çıkarılamaz; sadece istemcinin ön kontrol yansıması okunur.
- İstemci binary'si de bu klasörde yok (sadece map) → fonksiyon içi disassembly gerekirse
  harici olarak yapılmalı, adresler map'te.
- Map'teki bazı kayıtlar çakışıyor (aynı ofset iki sınıfta, örn. 0x760) — kullanmadan
  önce referans fonksiyon kontrol edilmeli.
- Koxp skill listesindeki 3-haneli sayılar (500..830) = `dwID % 1000` (suffix) —
  `Skill_Magic_Main_us.csv` ile doğrulandı. Suffix sınıflar arasında çakışabiliyor
  (500 = 105500 Hash / 107500 Through Shot); recv'de gelen tam dwID loglanmalı.
  Kaynak: `NOTES-skill-list-rogue.md`, `NOTES-skill-table-csv.md`.

## Açık uçlar / sonraki adımlar

1. Skill listesi: `Skill_Magic_Main_us.csv` elde → ID/ad/cooldown tablosu çıkarıldı
   (`NOTES-skill-table-csv.md`). Koxp değerleri **runtime'da bellekten** okur
   (`KO_PTR_TBL_SKILL=0x011299BC`, `KO_FNC_TABLE_FIND=0x004FA0E0`, satır 0xD0 —
   ayrıntı `NOTES-skill-table-csv.md` §8). Kalan: 107555 (0x1A423) satırını canlı
   dökerek offset eşlemesini kilitle — CSV kolon sırası ile haritadaki isimler
   arasında 0x50–0x74 bandında çelişki var, `iFlyingFX`/`iTargetFX`/`iTargetPart`
   haritada adlandırılmamış.
2. 0x31 hız denemesi: yukarıdaki tasarımı çalıştır, sunucu limitini ölç.
3. Genie görünürlük: 0x29 / 0x07 / 0x2F handler'larında `+0x760` (veya CPlayerOther'daki
   karşılığı) yazan kodu bul; hangi paketin genie yaydığını doğrula.
4. Paket izleme altyapısı: Wireshark/Npcap loopback → mitmproxy → socket hook
   (`KO_FNC_SEND_PACKET_CHECK` / `KO_OFF_SOCK_RECV_BUF`).
5. 0x760 çakışmasını netleştir (CPlayerMySelf genie bayrağı mı, CGameProcMain std::string mi).
6. **Effect-only 0x31 paket şablonu** — bayt düzeni: alt-tip baytı, skill ID alanı,
   hedef ID. Koxp'un 1 ms'lik kombo'sunun tek gereksinimi. Kaynak: canlı soket hook
   ya da koxp kaynağı (CastMagic: `0x008953E0` / `MsgSend_MagicProcess`: `0x0089B540`).
7. Sunucu per-skill pencere ölçümü: `A→A`, `A→B`, `A→B→A`, `A→A (hedef farklı)`.
   Beklenen: aynı skill penceresi 0.7–1.4 sn arası; farklı skill'de 1 ms kabul.
8. Skill listesi doğrulama: 3-haneli ↔ 6-haneli eşleşmesi **suffix** olarak çözüldü
   (`NOTES-skill-table-csv.md`). Kalan: canlı 0x31'de hangi kopyanın (1075xx / 1085xx)
   geldiğini recv loguyla kesinleştir.
9. Genie durdurma testi (2 hesap): A genie'de → B'den A'ya `0x2F` parti / `0x30` takas /
   `0x61` düello daveti; ardından KS ve mob lure. Hangisi genie'yi kesiyor? x64dbg'de
   `0x00821620`'de bp, `0x760`/`0x761` write izle. Ayrıntı: `ko-map/NOTES-genie-stop.md`.

## Çalışma kuralları

- `ko-2640-offsets.txt`'yi tam açma; daima `tools\q.py` ile sorgula.
- Yorumlara ihtiyaç varsa `ko-map/chunks/` içinden tek parça oku (40 KB altı).
- Map değişirse: `python tools\build_index.py`.
- Yeni bulgu → `ko-map/NOTES-*.md` dosyasına, bu README'nin ilgili bölümüne özet.
- Map formatı: `KEY=value ; [durum] (sıra) tip (fonksiyon) — açıklama`. Yanlış/şüpheli kaydı
  silme, not düş ve çakışmayı belirt.
- Yazarken her offset/opcode'un yanına **parantez içinde ne olduğu** yazılır
  (örn. `0x16C` (saldırı hızı çarpanı float)).

