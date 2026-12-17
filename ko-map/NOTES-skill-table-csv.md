# Skill_Magic_Main_us.csv — skill tablosu okuma notları

Kaynak: `Skill_Magic_Main_us.csv` (3889 satır, 38 kolon, UTF-8 BOM). Repo kökünde,
git'e eklenmedi. İçerik `Data\skill_magic_main_us.tbl` (satır 0xD0, global
`KO_PTR_TBL_SKILL=0x011299BC` (skill tablosu işaretçisi)) tablosunun CSV dökümü.
Bu dosya `NOTES-multi-skill.md` ve `NOTES-skill-list-rogue.md`'deki açık kalan
skill-sayısı ve cast/cooldown sorularını büyük ölçüde kapatıyor.

## 1) Birimler (kanıtlı)

| Kolon | Birim | Kanıt |
|---|---|---|
| `iCastTime` | **0.1 sn** | 107555 Arrow Shower = 15 → 1.5 sn; 107505 Fire Arrow = 13 → 1.3 sn; 108575 Blow Arrow = 0 → cast yok |
| `iReCastTime` | **0.1 sn** | 107552 Counter Strike = 600 → 60 sn; 108585 Power Shot = 600 → 60 sn; 107505 Fire Arrow = 32 → 3.2 sn |
| `iExhaustMSP` | MP | 150 (Arrow Shower), 400 (Power Shot) |

- `iCastTime == 0` → 0x31'de **Cast alt-tipi yok** (melee skillerin tamamı + 108575
  Blow Arrow). `iCastTime > 0` → normal akışta Cast paketi doğar.
- `iReCastTime == 0` → tabloda cooldown yok (3lü/5li dahil). Sunucunun yine de
  aynı skill ID'yi reddetmesi tablo dışı bir per-skill penceredir; `iCastTime`
  ile `iReCastTime` **ayrı** iki kuraldır.
- Uyarı: `iSkillOption` kolonu her satırda `iNeedLevel` ile birebir aynı çıkıyor
  (107555 → 55/55, 107515 → 15/15). Başlık kayması olabilir; bu kolona güvenmeden
  önce binary'den doğrula.

## 2) 3 haneli ↔ 6 haneli `dwID` eşleşmesi (çözüldü, tek uyarıyla)

**Kural: 3 haneli sayı = `dwID % 1000`** (6 haneli ID'nin son üç hanesi).

| Koxp sayısı | Okçu dwID'leri |
|---|---|
| 500 | 107500 / 108500 (Through Shot) |
| 505 | 107505 / 108505 (Fire Arrow) |
| 515 | 107515 / 108515 (Multiple Shot — 3lü) |
| 555 | 107555 / 108555 (Arrow Shower — 5li) |
| 562 | 108562 (Ice Shot) |
| 585 | 108585 (Power Shot) |

- Koxp listesindeki `500..585` = okçu usta ağacı, `600..685` = suikastçı,
  `700..760` = destek. Yani koxp sayıları suffix olarak tutuyor.
- **Uyarı — suffix sınıflar arasında çakışıyor:** `500` hem 105500 Hash (savaşçı)
  hem 107500 Through Shot (okçu); `515` hem 105515 Pierce hem 107515 Multiple
  Shot hem 109515 Fire Ball. Koxp listesi sınıf sekmesi olduğu için çakışma pratikte
  sorun değil; paket tarafında **recv'den gelen tam 6 haneli dwID loglanmalı**
  (`KO_OFF_SOCK_RECV_BUF=0xA4` (recv tamponu) — 0x31 yanıtı).
- 1075xx (Level 0–60) ve 1085xx (Level 0–80) iki ayrı okçu ağacı kopyası; isimler
  aynı, FX'ler farklı (107545 `iFlyingFX=10110` vs 108545 `iFlyingFX=10117`).
  Yeni skiller (Ice/Lightning Shot, Dark Pursuer, Blow Arrow, Blinding Strafe,
  Power Shot) yalnız 1085xx'te.

## 3) Okçu usta ağacı (1075xx ve 1085xx aynı; tablo sadeleştirildi)

| dwID | Ad | Lvl | MP | Cast (0.1s) | Recast (0.1s) | iFlyingFX | iTargetFX |
|---|---|---|---|---|---|---|---|
| 107500 | Through Shot | 0 | 15 | 13 | 0 | 532 | 551 |
| 107505 | Fire Arrow | 5 | 10 | 13 | 32 | 10110 | 101 |
| 107510 | Poison Arrow | 10 | 10 | 13 | 32 | 10116 | 801 |
| 107515 | Multiple Shot (3lü) | 15 | 40 | 13 | 0 | 10203 | 551 |
| 107520 | Guided Arrow | 20 | 40 | 13 | 0 | 592 | 550 |
| 107525 | Perfect Shot | 25 | 70 | 13 | 0 | 532 | 551 |
| 107530 | Fire Shot | 30 | 30 | 13 | 42 | 10110 | 101 |
| 107535 | Poison Shot | 35 | 30 | 13 | 42 | 10116 | 801 |
| 107540 | Arc Shot | 40 | 100 | 13 | 0 | 532 | 551 |
| 107545 | Explosive Shot | 45 | 50 | 13 | 42 | 10110 | 148 |
| 107550 | Viper | 50 | 50 | 13 | 42 | 10116 | 157 |
| 107552 | Counter Strike | 52 | 150 | 10 | 600 | 532 | 551 |
| 107555 | Arrow Shower (5li) | 55 | 150 | **15** | 0 | 10203 | 551 |
| 107557 | Shadow Shot | 57 | 200 | 13 | 0 | 592 | 550 |
| 107560 | Shadow Hunter | 60 | 300 | 13 | 0 | 592 | 550 |
| 108562 | Ice Shot | 62 | 200 | 13 | 60 | 10118 | 145 |
| 108566 | Lightning Shot | 66 | 200 | 13 | 60 | 10119 | 154 |
| 108570 | Dark Pursuer | 70 | 350 | 13 | 0 | 592 | 550 |
| 108575 | Blow Arrow | 72 | 200 | **0** | 0 | **0** | 10002 |
| 108580 | Blinding Strafe | 75 | 300 | 13 | 600 | 10204 | 550 |
| 108585 | Power Shot | 80 | 400 | 13 | 600 | 10204 | 160 |

Tüm satırlarda `iTarget=7` (düşman), `dw1stTableType=2` (okçu tipi) — 108575
hariç: `dw1stTableType=1` (melee tipi), `iValidDist=5`, `iFlyingFX=0`. Blow Arrow
okçu ağacında olmasına rağmen melee gibi davranıyor (cast yok, mermi yok).
`iValidDist` diğer okçu skillerinde 0 (menzil bu alanda tutulmuyor olabilir; Tip-2
alt tablosundaki `+0x10 iAddDist` adayı).

## 4) `iFlyingFX` = 0x31 Flying alt-tipi göstergesi

- Okçu skillerinde `iFlyingFX` dolu (532/592/10110/10116/10118/10119/10203/10204)
  → normal akışta Cast → Flying → Effect.
- Melee skillerinde ve 108575'te `iFlyingFX=0` → Flying alt-tipi hiç doğmaz;
  bunlarda Effect-only "doğal" akış.
- 3lü (107515) ve 5li (107555) aynı `iFlyingFX=10203`'ü paylaşıyor; fark `iCastTime`
  (13 vs 15).
- Koxp'un iki tekli skill'i Effect-only göndermesi için adaylar: `iCastTime>0` &
  `iFlyingFX>0` satırların tamamı (Fire Arrow, Poison Arrow, Through Shot, Guided
  Arrow, Perfect Shot, Arc Shot, Shadow Shot, Shadow Hunter, ...).

## 5) Sunucu aynı-skill penceresi için yeni hipotez

Ölçülen kabul aralığı: `0.7 sn < P ≤ 1.4 sn` (5li→3lü→5li kombosundan daraltıldı).
Tabloda 3lü'nün `iCastTime=13` (1.3 sn), 5li'nin `iCastTime=15` (1.5 sn).

> Hipotez: sunucu aynı skill ID için "son kullanım + iCastTime" (okçu için 1.3–1.5 sn)
> kadar süre bekliyor; `iReCastTime=0` olması bunu kaldırmıyor.

Fuzzer'da `A→A` taramasını 10 ms adımla **1.2–1.6 sn** bandına odakla; sonuç
`(skill, hedef)` matrisiyle (`A→A` farklı hedef) birlikte bu hipotezi kesinleştirir.


## 6) Diğer alanlar (kısa)

- `iTarget`: 7 düşman, 2 dost/hedef, 1 kendine, 6 parti, 10/11/13 alan, 33 alan/parti.
- `iNeedSkill` (4 haneli aile): 1010/1020/1030/1040 temel sınıflar; 1050/1055–1057
  savaşçı usta; 1075/1085 okçu usta; 1095–1097 büyücü ateş/buz/yıldırım; 1105–1107
  Karus kopyaları; 1115/1125 rahip; 1145/1155 "Counter Attack" seti.
- `dw1stTableType`: 1 melee, 2 okçu, 3 büyü, 4 buff, 5 durum temizleme, 6 dönüşüm,
  7 zihin kontrolü, 8 teleport/summon, 9 invis/detect → haritadaki `Skill_Magic_1..9.tbl`
  sırasıyla uyumlu.
- `iSelfAnimID1`: okçu skilleri hep 26; buff'lar 18/24; büyüler 16. Animasyon
  uzunluğunun skill tamamlanmasıyla ilgisi yok (ok ~0.7 sn'de çıkıyor).
- 300xxx satırları yaratık skilleri; 490/500/510/511xxx eşya/scroll skilleri (örn.
  511566 "Special Defense Increase Scroll (Bow)") → item-use opcode eşlemesinde işe yarar.

## 7) Bu CSV'nin çözmediği konular

- 0x22 (WIZ_TARGET_HP, istemci→sunucu hedef/attack bildirimi) → 0x08 (WIZ_ATTACK,
  sunucu hasar yayını) basic attack akışı ve "çift R" — skill tablosunun konusu değil.
- Çift silah (dual wield) kuralları — tabloda silah alanı yok (`NOTES-skill-weapon.md`).
- 0x31 tel düzeni (alt-tip baytı, skill ID, hedef ID) — canlı capture şart.
- Sunucu per-skill pencere süresi — tablo yalnız hipotez verir (§5), ölçüm gerekli.
- Client struct ofset eşlemesi: CSV kolon sırası `__TABLE_UPC_SKILL` (0xD0 satır)
  alanlarını adlandırıyor; haritadaki kayıt `+0x58/+0x60` FX, `+0x70` dwMoral,
  `+0x74` iNeedLevel, `+0x8C` iCastTime, `+0x90` iReCastTime, `+0x9C` byTarget.
  CSV'deki `iFlyingFX`, `iTargetFX`, `iTargetPart` yeni alanlar — offset'leri
  (muhtemel aday: `+0x64`/`+0x68`/`+0x6C`) binary'den doğrulanmalı.

