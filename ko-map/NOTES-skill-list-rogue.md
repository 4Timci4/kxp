# Skill listesi (koxp kaynağından) — Rogue / Priest / Mage / Warrior

Kaynak: piyasadaki koxp'un Delphi sabit listesi (Ritmada'dan).
Biçim: `Ad → TObject*(sayı)`.

> **Çözüldü (kısmen):** sayılar `dwID % 1000` (6 haneli ID'nin son üç hanesi).
> Örn. 515 → 107515 / 108515 Multiple Shot, 555 → 107555 / 108555 Arrow Shower.
> **Uyarı:** suffix sınıflar arasında çakışıyor (500 = 105500 Hash savaşçı /
> 107500 Through Shot okçu); koxp listesi sınıf sekmeli olduğu için pratikte sorun
> yok, paket tarafında recv'den gelen tam dwID loglanmalı.
> Kanıt ve birimler: `NOTES-skill-table-csv.md` (`Skill_Magic_Main_us.csv`).

## Rogue — Archery (okçu)

| Skill | Sayı |
|---|---|
| Through Shot | 500 |
| Fire Arrow | 505 |
| Poison Arrow | 510 |
| Multiple Shot (kaynakta "Mutiple") | 515 |
| Guided Arrow | 520 |
| Perfect Shot | 525 |
| Fire Shot | 530 |
| Poison Shot | 535 |
| Arc Shot | 540 |
| Counter Strike | 552 |
| Arrow Shower | 555 |
| Shadow Shot | 557 |
| Shadow Hunter | 560 |
| Ice Shot | 562 |
| Lighting Shot | 566 |
| Dark Purseur | 570 |
| Blow Arrow | 575 |
| Blinding Strafe | 580 |
| Power Shot | 585 |

## Rogue — Assassin (yakın dövüş)

| Skill | Sayı |
|---|---|
| Stroke | 1 |
| Stab | 5 |
| Stab2 | 6 |
| Jab | 600 |
| Blood Drain | 610 |
| Pierce | 615 |
| Shock | 620 |
| Illusion | 630 |
| Thrust | 635 |
| Cut | 640 |
| Stealth | 645 |
| Vampiric Touch | 650 |
| Spike | 655 |
| Throwing Knife (kaynakta "Throing") | 656 |
| Bloody Beast | 670 |

## Rogue — Support

| Skill | Sayı |
|---|---|
| Sprint | 1 |
| Swift | 10 |
| Strength of wolf | 30 |
| Hide | 700 |
| Evade | 710 |
| Cat's eye | 715 |
| Light Feet | 725 |
| Safety | 730 |
| Lupine Eyes | 735 |
| Scaled Skin | 760 |
| Stealth | 645 |
| Critical Point | 685 |
| Magic Shield | 802 |

## Priest — Basic / Heal / Restore / Buff / Attack (özet)

- Basic: Stroke 1, Light Strike 3, Brightness 8, Light Magic Attack 18, Light Counter 24, Critical Light 33
- Heal: Minor Healing 500, Healing 509, Collision 511, Major Healing 518, Shuddering 520, Cure Curse 525, Great Healing 527, Blasting 529, Cure Disease 535, Massive Healing 536, Superior Healing 545
- Restore: Light Restore 503, Restore 512, Major Restore 521, Great Restore 530, Massive Restore 539, Superior Restore 548
- Buff: Insensibility Skin 603, Grace 606, Resist all 609, Insensibility shell 612, Brave 615, Insensibility armor 621, Strong 624, Bright Mind 627, Wildness 629, Insensibility shield 630, Hardness 633, Calm mind 636, Insensibility barrier 639, Mightness 642, Fresh mind 645, Insensibility protector 651, Undying 654, Heapness 655, Greatness 656, Massiveness 657, Insensibility Peel 660, Imposingness 670, Bless of God 671, Massive Binder 672, Round Insensibility 673, Insensibility Guard 674, Superioris 675, Counter Curse 676
- Attack: Malice 703, Collapse 650, Harsh 641, Wrath 611, Collission 511, Shuddering 520, Ruin 542, Hellish 551, Wield 620, Judgment 802, Helis 815

## Mage — Fire / Ice / Lightning / Master (özet)

- Fire: Burn 503, Resist Fire 506, Blaze 509, Fire Ball 515, Ignition 518, Endure Fire 524, Fire Spear 527, Fire Blast 535, Hell Fire 539, Fire Blade 542, Specter Of Fire 543, Inferno 545, Immunity Fire 548, Pillar Of Fire 551, Fire Thorn 554, Manes Of Fire 556, Fire Impact 557, Supernova 560, Incineration 570, Meteor Fall 571, Fire Staff 572, Fire Armor 573, Vampiric Fire 574, Igzination 575
- Ice: Freeze 603, Resist cold 606, Chill 609, Frozen armor 612, Ice arrow 615, Solid 618, Endure cold 624, Frozen shell 630, Ice burst 633, Ice blast 635, Frostbite 639, Frozen Blade 642, Specter of Ice 643, Blizzard 645, Immunity cold 648, Ice comet 651, Ice barrier 654, Manes of Ice 656, Ice Impact 657, Frost Nova 660, Prismatic 670, Ice Storm 671, Ice Staff 672, Ice Armor 673, Freezing Distance 674
- Lightning: Charge 703, Resist lightning 706, Counter spell 709, Lightning 715, Static hemisphere 718, Endure lightning 724, Thunder 727, Thunder burst 733, Thunder blast 735, Discharge 739, Charged Blade 742, Specter of Thunder 743, Thundercloud 745, Immunity Lightning 748, Static Orb 751, Static Thorn 754, Manes of Thunder 756, Thunder Impact 757, Static Nova 760, Light Shock 762, Stun Cloud 770, Chain lightning 771, Light Staff 772, Blink 774
- Master: Absolute Power 802, Guard Summon 826

## Warrior — Basic / Attack / Defence / Passion / Master / Support (özet)

- Basic: Stroke 1, Slash 3, Crash 5, Piercing 9
- Attack: Hash 500, Hoodwink 505, Shear 510, Pierce 515, Leg Cutting 520, Carving 525, Sever 530, Prick 535, Multiple Shock 540, Cleave 545, Mangling 550, Thrust 555, Sword Aura 557, Sword Dancing 560, Howling Sword 570, Blooding 575, **Hell Blade 580**
- Defence (aktif): Binding 630, Provoke 645 (diğerleri yorum satırı)
- Passion: Pain Killer 710, Blade of Hate 725, Nimble Wind 735, Quake 760, Berserk Echo 770, Cry Echo 782
- Master: Scream 802, Exceed Break 815, Shock Stun 820
- Support: Sprint 2, Defense 7, Gain 705, Rise 710, Outrage 720, Restoration 730, Blaze Killer 731, Return to Life 740, Regeneration 750, Frenzy 755, Berserker 770, HP Booster 780, Battle Cry 783, Wall of Iron 675, Iron Body 680

## Notlar / tutarsızlıklar
- Listede tekrar var: Stealth 645 (Assassin + Support), Stroke 1 (Rogue Assassin + Priest + Warrior).
- Yazım hataları: "Mutiple Shot", "Throing Knife", "Lighting Shot", "Dark Purseur", "Collission".
- "3lü" = Multiple Shot 515, "5li" = Arrow Shower 555.
- Çoklu atış (Çiftli / Ultra Çiftli Ok) için "tekli ok" adayları:
  500, 505, 510, 520, 525, 530, 535, 540, 552, 557, 560, 562, 566, 570, 575, 580, 585.
- Piyasa seçenekleri: **Çiftli Ok** = 3lü/5li + bir tekli (başlangıç paketi **var**);
  **Ultra Çiftli Ok** = iki tekli (başlangıç paketi **yok** → Effect-only, 1 ms arayla).
  Ayrıntı: `NOTES-multi-skill.md`.
