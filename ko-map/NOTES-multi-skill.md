# Çoklu skill / okçu kombo — gözlem + mekanizma taslağı

## Canlı gözlem (Ritmada)
- Arrow Shower (5 ok) ve Multiple Shot (3 ok) skillerinin **cooldown'u yok**
  (tablo `iReCastTime` 0/çok küçük).
- Elle yapılabilen en hızlı kombo:
  5li → animasyon iptali → 3lü → (tekrar) 5li.  → kabul.
- 5li → animasyon iptali → 5li → **sunucu kabul etmiyor**.

## Çıkarım
- Sunucu **skill ID başına** sert bir tekrar penceresi tutuyor (tablo dışı,
  sabit). Aynı ID kısa aralıkla iki kez gelirse ikinci reddedilir.
- Farklı skill ID'ler birbirini bloklamıyor → iki farklı skill aynı anda
  (aynı tick) gönderilebilir.
- "Animasyon iptali" istemci tarafı bir numara: `KO_OFF_CASTING_SKILL_ID=0x1170`
  kilidini aşmak. Sunucu bunu görmez; sunucunun gördüğü iki farklı 0x31 Cast.

## Koxp akışı: Cast/Flying atlanıyor, sadece Effect (damage)

Ritmada'nın senaryosu:

```
LEGAL:  mob spawn → hedef seç → skill bas → animasyon → 0.7 sn sonra ok çıkar
        → moba çarpar → damage
KOXP:   mob spawn → hedef seç → moba damage (tek paket)
```

- Koxp, 0x31'in **Effect** alt-tipini doğrudan istemci→sunucu basıyor; Cast ve Flying yok.
- Sunucu "Cast/Flying gelmiş mi" diye bakmıyor (en azından koxp'un kullandığı yolda).
- Effect alt-tipi normalde sunucunun istemciye gönderdiği "hasar uygulandı" mesajı;
  koxp aynı alt-tipi ters yöne basıyor ve sunucu ayırt etmiyor.
- "Çiftli Ok (başlangıç paketi var)" = Cast içeren yol (normal akışa yakın, daha yavaş).
- "Ultra Çiftli Ok (başlangıç paketi yok)" = iki Effect-only paketi 1 ms arayla.
- Kalan tek gereksinim: Effect alt-tipli 0x31 bayt şablonu (skill ID alanı, hedef ID,
  alt-tip baytı). Bulunursa 5li+3lü 1 ms arayla; sonra 5li+5li ile aynı-skill
  penceresi Effect-only yolda da var mı test edilir.

## 0x31 alt-tipleri — "start paketi" = Cast
Piyasa yapımcısının ifadesi (Ritmada'ya): *"melee skillerde başlangıç paketi yok,
sadece damage paketi var. Ok, mage cast ve priest büyü skillerinde start paketi var."*

| Skill tipi | Aşamalar | Notlar |
|---|---|---|
| Melee (Tip-1) | Effect (damage) tek başına | Cast/cast aşaması yok |
| Okçu (Tip-2) | Cast → Flying → Effect | Flying sadece burada |
| Mage (Tip-3) | Cast → Effect | |
| Priest büyüsü | Cast → Effect | |

- "Start" = 0x31'in **Cast** alt-tipi (KO_FNC_MAGIC_SEND_PKT notu: Cast/Flying/Effect).
- Ret sinyali Cast kapısında oluşur: Cast yolla, Effect gelmezse red.
- Aynı skill ID'nin Cast'i tekrarı reddediliyor (skill zaten uçuyor/başlatılmış);
  farklı skill ID'ler birbirini bloklamıyor → aynı anda N skill = N farklı ID'den
  N Cast paketi aynı tick'e.
- Melee'de "seri atış" = yalnızca damage alt-tipli 0x31'lerin hızı.

## İstemci tarafı kilitler
- `KO_OFF_CASTING_SKILL_ID=0x1170` (-1 = yok, 0x008917D0 & 0x0089D2E0 kullanır)
- `KO_OFF_MAGIC_GLOBAL_DELAY=0x1D0` (float)
- `KO_OFF_MAGIC_RECAST_MAP=0x70` (eleman +0xA0 = float kalan; cooldown yoksa zaten 0)
- `KO_OFF_TBL_SKILL2_NEED_ARROW=0x14` (iNeedArrow) — iki skill toplam ok tüketir
- Akış: `CastMagic` 0x008953E0 → `MsgSend_MagicProcess` 0x0089B540 → 0x31
  → yanıt `MsgRecv_MagicProcess` 0x0081F6D0

## Feature: A/B alternasyon motoru
- A = Arrow Shower (dwID 107555 El Morad / 108555 Karus), B = Multiple Shot
  (dwID 107515 / 108515) — `Skill_Magic_Main_us.csv` / `skill_magic_main_us.tbl`
- Tablo değerleri: A `iCastTime=15` (1.5 sn), B `iCastTime=13` (1.3 sn), ikisinde
  `iReCastTime=0` (cooldown yok), `iFlyingFX=10203`, `iTarget=7` (düşman).
  Ayrıntı: `NOTES-skill-table-csv.md`.
- Döngü: A → B → A → B; her gönderimde `0x1170=-1`, `0x1D0=0`
- Hedef: A ve B aynı tick (0–20 ms); ret gelirse 50 ms adım ile aralık aç
- Ret tespiti: 0x31 yanıtında Effect yok
- Aynı-skill penceresi hipotezi: "son kullanım + iCastTime" → A→A taramasını
  1.2–1.6 sn bandında 10 ms adımla yap

## Ölçülecek sayılar (fuzzer) — sunucu per-skill pencere matrisi

Sunucunun tuttuğu şey "skill ID başına son uygulama zamanı" (`last_hit[skill_id]`).
Tek sayı değil, dört boyut:

| Test | Soru | Tarama |
|---|---|---|
| `A → A` (aynı skill, aynı mob) | pencerenin kendisi | 50 ms adım, 50..1500 ms → ilk kabul |
| `A → B` (iki farklı skill, aynı mob) | farklı skill birbirini etkiliyor mu | 1 ms kabul beklenir |
| `A → B → A` | A'nın ikinci gelişi kendi son kullanımına mı, aradaki B'ye mi bakıyor | A, 1 ms, B, hemen A |
| `A → A` (hedef farklı) | pencere skill'e mi, (skill, hedef) çiftine mi bağlı | mob1'e A, 1 ms, mob2'ye A |

- 4. satır kabul edilirse limit `(skill, hedef)` çiftinde → iki moba dönüşümlü tek skill
  yeterli olur, ikinci skill'e gerek kalmaz.
- Aynı-skill penceresi için daraltılmış aralık: 0.7 sn (ok çıkışı) < P ≤ 1.4 sn (5li→3lü→5li kombosu).
- Aynı tick iki Cast: kabul mü, sıra önemli mi.

## Ölçülecek üç sayı (fuzzer)
1. Aynı skill tekrar penceresi (5li→5li kabul edilen en küçük ms)
2. Farklı skill aralığı (5li→3lü kabul edilen en küçük ms)
3. Aynı tick iki Cast: kabul mü, sıra önemli mi
