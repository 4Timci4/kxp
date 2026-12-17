# Rogue + bow + assassin skill (melee) — istemci tarafı iz

## Skill tablosu (__TABLE_UPC_SKILL, satır 0xD0) alan listesi — tam 44 alan
Silah türü gereksinimi (bow/dagger/…) diye bir alan YOK.
Kullanım koşulu alanları:
- `KO_OFF_TBL_SKILL_LEVEL=0x74`  iNeedLevel
- `KO_OFF_TBL_SKILL_POINT=0x78`  iNeedSkillPoint
- `KO_OFF_TBL_SKILL_EXHAUST_HP=0x7C` / `_MSP=0x80`
- `KO_OFF_TBL_SKILL_USE_ITEM=0x88` dwNeedItem (taş/eşya)
- `KO_OFF_TBL_SKILL_TYPE1=0xA0` dw1stTableType → 1=melee fiziksel, 2=okçu menzilli, 3=büyü, 4=buff
- `KO_OFF_TBL_SKILL_RANGE=0xA8` iValidDist (menzil)
- Tip-2 alt tablosunda `KO_OFF_TBL_SKILL2_NEED_ARROW` (ok tüketimi)

## İstemci akışı
- `CMagicSkillMng::CastMagic` (0x008953E0) → `MsgSend_MagicProcess` (0x0089B540) → Opcode 0x31
- Yanıt: `CGameProcMain::MsgRecv_MagicProcess` (0x0081F6D0), 0x31 alt-tipleri Cast/Flying/Effect
- `KO_OFF_MAGIC_SKILL_MNG=0x4A8`, `KO_OFF_CASTING_SKILL_ID=0x1170` (-1 = yok)
- `KO_OFF_MAGIC_TARGET_ID=0x50`, cooldown haritası `KO_OFF_MAGIC_RECAST_MAP=0x70`, global delay `KO_OFF_MAGIC_GLOBAL_DELAY=0x1D0`

## Sonuç
- Tabloda silah alanı yok → istemcide "bow takılı, melee skill blok" şeklinde
  veri-tabanlı bir kapı izi YOK. Skill öğrenildiyse 0x31 paketini göndermek mümkün.
- Karar sunucuda: Tip-1 (melee) skill + bow → sunucu menzil/silah/tip doğrulaması
  yapıyorsa "failed" döner; cooldown/hasar oluşmaz.
- Doğrulama: bow takılıyken assassin skill'ini dene, 0x31 yanıtına bak.
