# 日ノ本鯖 テクスチャ（リソースパック）

Minecraft サーバー「日ノ本鯖」の、リソースパックの元データです。魚・料理・餌・釣竿・クーラーボックスの見た目を、アイテムの `item_model`（`hnmt:fish/<ID>` など）で差し替えます。サーバーのプラグイン（[hnmt-core](https://github.com/hnmt-mc/hnmt-core)）は、アイテムの名前を指すだけなので、**このパックがなくても、元のバニラの見た目で動きます**。

## 権利
**すべての権利を留保します。** このリポジトリは、公開していますが、許可なく、コピー・改変・再配布・他のサーバーでの利用はできません。ライセンス（利用許諾）は、設定していません。魚の元絵には、画像生成の出力を使い、あとから、整えています（作り方は `art/README.md`）。

## 配り方（サーバー運営向け）
- タグ（`v0.1.0` の形）を push すると、GitHub Actions が、検査して、リリースに2つを付けます。
  - `hnmt-textures.zip`: 配布用の3D版。
  - `pack.json`: 更新の情報（`version`・`url`・`sha1`・`id`）。
- hnmt-core は、`https://github.com/hnmt-mc/hnmt-textures/releases/latest/download/pack.json` を読み、Java版で参加した人へ、パックを送ります（統合版には送りません）。**パックを更新するには、新しいタグを打つだけ**で、サーバーの設定変更も、再起動も要りません（次の参加から、新しい版が配られます）。
- 統合版（Geyser）用には、リリースに、さらに4つが付きます（くわしくは下の「統合版（Geyser）」）。
  - `hnmt-bedrock.mcpack`: 統合版用のパック。
  - `hnmt.json`: Geyser のカスタムアイテムの対応づけ。
  - `hnmt_blocks.json`: Geyser のカスタムブロックの対応づけ（精米機）。
  - `bedrock.json`: 更新の情報（各ファイルの `name`・`target`・`url`・`sha1`）。
- 手でパックを入れたい人は、[リリース](https://github.com/hnmt-mc/hnmt-textures/releases/latest)から、`hnmt-textures.zip` を、`.minecraft/resourcepacks/` に置いてください。

---


釣りの魚、カスタム釣竿、餌の見た目のリソースパックです。プラグイン（hnmt-core）は、アイテムの `item_model` で `hnmt:fish/<ID>`・`hnmt:rod/<ID>`・`hnmt:bait/<ID>` を指しているだけなので、**このパックを入れなければ、元のバニラの見た目で表示されます**（プラグインの動作は変わりません）。

- 対象: Minecraft 1.21.11〜26.3（`pack.mcmeta` の `min_format` は 75、`max_format` は 97）。新しい版が出たときは、公式情報で確認し、「銃の一人称の腕」の overlay も足してください。
- **ゲーム内での見え方は、まだ確認していません**（特に、3D版の GUI の中の角度と、額縁の向き）。

## 中身
| 場所 | 内容 |
| --- | --- |
| `assets/hnmt/textures/item/fish/<ID>.png` | 魚12種のテクスチャ（32x32のドット絵） |
| `assets/hnmt/textures/item/rod/<ID>.png` | 釣竿7本のテクスチャ（32x32。`_cast` は投げた状態） |
| `assets/hnmt/textures/item/bait/<ID>.png` | 餌4種のテクスチャ（32x32。`make_bait_art.py` で作る、輪郭のはっきりした絵） |
| `assets/hnmt/models/item/…` | 平らなアイコン版のモデル |
| `assets/hnmt/items/…` | 見た目の定義（釣竿は、投げた状態への切り替え付き） |
| `models3d/fish`・`models3d/bait` | 3D版のモデル（直方体の `elements`）。釣竿は、3D版も平らなので、ない |
| `models3d/dish` | 器と盛り付けを別々に組んだ料理32品の3Dモデル |
| `blockbench/dish` | 料理のBlockbench編集元。32×32テクスチャを埋め込み済み |
| `blockbench/board`・`assets/hnmt/models/block/board.json` | まな板のブロック（台の上にまな板と包丁が乗った形）の編集元とモデル |
| `assets/hnmt/textures/item/dish3d` | 料理3D版専用の32×32 UVアトラス。2Dアイコンとは別に管理 |
| `assets/hnmt/textures/item/rtp/<列>_<行>.png` | RTPの地図壁のタイル（128×128、6×6）。額縁の `item_model`（`hnmt:rtp/<列>_<行>`）から参照 |
| `assets/hnmt/items/rtp/<列>_<行>.json` | RTPタイルのアイテム定義。`item_model`（`hnmt:rtp/<列>_<行>`）から参照され、モデル `hnmt:item/rtp/<列>_<行>` を指す |
| `assets/hnmt/models/item/rtp/<列>_<行>.json` | RTPタイルのモデル。額縁で1ブロック大になるよう `display.fixed` を拡大 |
| `assets/hnmt/textures/item/ore/<ID>.png` | 原石3種・鉱石11種・くず石・鍵2種（16x16。`make_ore_art.py` で作る） |
| `tools/` | テクスチャとモデルを作るスクリプト、zip を作るスクリプト |

魚の ID: `unagi`・`salmon`・`kohada`・`konoshiro`・`tai`・`hirame`・`saba`・`hamachi`・`buri`・`ika`・`kanpachi`・`maguro`（出世魚は、若魚と成魚で別の見た目）。
釣竿の ID: `bamboo`・`keiryu_nami`・`keiryu_jo`・`iso_nami`・`iso_jo`・`fune_nami`・`fune_jo`。餌の ID: `mimizu`・`ebi`・`iwashi`・`ika_no_mi`。

## 妖怪（夜の妖怪退治）の鳴き声と頭の飾り

hnmt-core 1.96.0 の夜の妖怪退治（小鬼・河童・骸骨・大鬼）の、鳴き声と頭の飾りです。**どちらも仮の素材**で、運営があとで差し替えます（同じファイル名で置き換えるだけ）。`pack.json` の `capabilities` に `yokai-v1` が載るのは、12の鳴き声と4つの飾りがすべて ZIP に入っているときだけです。このパックを読み込んだ Java 版の人にだけ、専用の音と飾りが出ます（それ以外は、バニラの音・飾りなし）。統合版は未対応です。

| 場所 | 内容 |
| --- | --- |
| `assets/hnmt/sounds/yokai/<名前>_<場面>.ogg` | 鳴き声12種（モノラルの Ogg Vorbis。場面は `ambient`・`hurt`・`death`） |
| `assets/hnmt/sounds.json` | 音の定義 `yokai.<名前>.<場面>` |
| `assets/hnmt/items/yokai/<名前>.json`・`models/item/yokai/<名前>.json` | 頭の飾りのアイテム定義とモデル（小鬼の角・河童の皿・骸骨の冠・大鬼の角と輪） |
| `assets/hnmt/textures/item/yokai/parts.png` | 4種が共通で使う、色を塗り分けた 16x16 の絵 |

- 作り方は `tools/make_yokai.py`（絵・モデル・定義・`sounds.json`）。`--sounds` を付けると、numpy と soundfile で鳴き声の ogg を作り直します（ogg は入れてあるので、作り直すときだけ。`pip install numpy soundfile`）。
- 検査は `tools/test_yokai_assets.py`。ogg がモノラルの Vorbis か、モデルの UV が絵の中に収まるか、目印が材料のそろったときだけ載るか、を見ます。
- **ゲーム内での見え方・聞こえ方は、まだ確認していません**（特に、頭の飾りの大きさと位置）。

## 料理・素材の追加分

元のアイコンは32×32・RGBA・透過PNGです（米作り7種類だけは、バニラの作物に近い16×16です）。魚12・釣竿14状態・餌4・料理32・素材3・米作り7の計72種類があります。
料理3D版には、別途32枚の32×32・RGBAのUVアトラスを用意しています。
料理は`textures/item/dish/<ID>.png`・`items/dish/<ID>.json`・`models/item/dish/<ID>.json`、
米・いくら・まな板は`rice`・`ikura`・`board`として各ディレクトリの直下に置いています。
3Dモデルも`models3d/dish`および`models3d`直下へ収録しています。
料理と素材をJava側のitem_modelへ接続する変更は含めていません。

[絵の編集元・種類ごとの特徴・実物の釣竿の参考資料](art/README.md)も参照してください。

## 米作りのモデル

苗・刈った稲・精米機と、田んぼの成長3段階を追加しています。
炊いたあとのご飯 `hnmt:rice` はそのままで、新しい7種類は `hnmt:rice/<名前>` です。

| 名前 | 見た目 |
| --- | --- |
| `seedling` | 赤いひもで根元をまとめた緑の苗（平らなアイコン） |
| `stalk` | 黄金色の穂が垂れた稲の束（平らなアイコン） |
| `grain` | 白っぽい粒の小さな山（精米機で精米した、炊く前の米。平らなアイコン） |
| `mill` | 木の胴に鉄のたがを巻き、上に漏斗、前に出口、横にはずみ車と朱の取っ手がある精米機（直方体15個） |
| `plant_seedling` | 田んぼの短い苗（バニラの作物と同じ、交差した板2枚） |
| `plant_growing` | 葉が伸びた緑の稲（交差した板2枚） |
| `plant_mature` | 黄金色の穂が垂れた、刈り取り前の稲（交差した板2枚） |

![米作り7種類のBlockbenchプレビュー](art/rice-preview.png)

編集元は `blockbench/rice/<名前>.bbmodel` です。Blockbench の **Java Block/Item** で開けます。
32×32のテクスチャを埋め込み、茎・葉・穂は `Stalk`・`Leaves`・`Ear`、精米機は `Base`・`Body`・`Hopper`・`Parts` に分けています（`tools/export_rice_mill.py` で作ります）。
モデルは Minecraft 1.21.11 向けに書き出しています。1品につきテクスチャ1枚、直方体と標準の回転だけを使用します。

書き出し先は `models3d/rice/<名前>.json` と `assets/hnmt/textures/item/rice/<名前>.png` です。
`assets/hnmt/models/item/rice/` は平らなアイコン版です。`make_models.py` は、米作りのBlockbench書き出しを上書きしません。

田んぼ用は足元を `y=-1` まで伸ばし、幅を1ブロックの内側に収めています。
精米機の底は `y=0` で、既存のハーフブロックの上に重ねる前提です。
`fixed` は回転なし・平行移動なし・等倍です。Blockbench の書き出しで既定値が省略されても、同じ配置になります。
**ゲーム内の高さ・手持ち・GUI表示は未確認です。統合版の対応表には、この6種類をまだ追加していません。**

座標から作り直す場合は、先にBlockbenchでの手編集を保存・コミットしてください。次の処理は編集元を上書きします。

```sh
python3 tools/make_rice_models.py
PLAYWRIGHT_MODULE="$(pwd)/build/blockbench-tools/node_modules/playwright" \
  node tools/blockbench_rice.cjs
python3 tools/make_rice_models.py --review
python3 -m unittest discover -s tools -p test_rice_models.py
sh tools/build_zip.sh
python3 tools/verify_pack.py
```

Playwrightの準備は「料理の3Dモデルを編集する」と共通です。
`CHROME_PATH` を指定すると、インストール済みのChromeを利用できます。
Blockbench Web 5.2.2で7種類の書き出しと、編集元の再読み込みを確認しています。
プレビューと確認記録は `build/rice3d/` に出力します。Blenderは使用しません。

## 食べ物のモデル

餅・団子・粉・麺・お茶・南蛮菓子・そばと茶の苗と作物・5つの道具（臼と杵・挽き臼・麺打ち台・茶釜・南蛮菓子の窯）を追加しています。
名前は `hnmt:food/<名前>` です。16×16の絵は、`tools/make_wafu_food.py` が作ります（絵の編集元は、この道具です）。

| 種類 | 名前 | 見た目 |
| --- | --- | --- |
| 材料 | `buckwheat` `tea_leaf` `wheat_flour` `buckwheat_flour` `matcha_powder` `chawan` | 平らなアイコン |
| 料理・飲み物 | `mochi` `dango` `udon` `soba` `konpeito` `kasutera` `green_tea` `matcha` | 平らなアイコン |
| 苗 | `buckwheat_seedling` `tea_seedling` | 平らなアイコン |
| 道具 | `mortar` `grinder` `noodle` `kettle` `oven` | 直方体のモデル（`models3d/food`）と、平らなアイコン（`<名前>_icon.png`） |
| 作物 | `buckwheat_plant_*` `tea_plant_*`（`seedling` `growing` `mature`） | 交差した板2枚（米作りの稲と同じ。持ち物のアイテムではない） |

統合版（Geyser）の対応は、材料・料理・苗・道具の21種類です（作物は、稲と同じく見せかけの表示で、対象にしません）。
元のアイテムは、材料が火打石、料理と飲み物がパン、苗が小麦の種、道具がそれぞれ別のハーフブロックです。

```sh
python3 tools/make_wafu_food.py            # 絵とモデルを書き出す
python3 tools/make_wafu_food.py --preview  # 絵を拡大して並べる（build/food/preview.png）
```

## 刀と鞘のモデル

刀（鉄・ダイヤ・ネザライト）・妖刀・名刀（和泉守兼定・長曽祢虎徹）・刺股・レイピアと、鞘（空と、刀が入った状態）を追加しています。
名前は `hnmt:sword/<名前>` です。32×32の平らなアイコンで、`tools/make_blades.py` が作ります（絵の編集元は、この道具です）。

| 名前 | 見た目 | 持ち方 |
| --- | --- | --- |
| `katana_iron` `katana_diamond` `katana_netherite` `youtou` `meito_izumi` `meito_nagasone` `sasumata` `rapier` | 刀・刺股・レイピア | 剣と同じ（`item/handheld`） |
| `sheath` `sheath_full` | 鞘（空・刀入り） | 物のように（`item/generated`） |

統合版（Geyser）は、10種類すべてを対応づけます。元のアイテムは、刀・名刀・刺股・レイピアがバニラの剣（鉄・ダイヤ・ネザライト）、鞘が火打石です。

## 刀の音

`assets/hnmt/sounds.json` と `assets/hnmt/sounds/blade/` に、刀の音を入れています。

| 音の名前 | 場面 |
|---|---|
| `hnmt:blade.draw` / `blade.sheath` | 鞘から抜く / しまう |
| `blade.iai` | 居合の一撃 |
| `blade.dash` | レイピアの踏み込み |
| `blade.youtou` | 妖刀の吸血 |
| `blade.swing` / `blade.strike` / `blade.sweep` / `blade.crit` | 刀を持った攻撃の、振る・当てる・薙ぎ払う・クリティカルの音（バニラの攻撃の音の代わり） |

上の5つがすべて入っているときだけ、`pack.json` の `capabilities` に `blade-sounds-v1` が載ります。攻撃の4つまで入っているときは、`blade-attack-sounds-v1` も載ります。対応版 hnmt-core は、この目印を見て、パックの音が入っている Java 版の人にだけパックの音を鳴らします。パックを入れていない人（統合版を含む）には、バニラの音のままです。

## 銃と弾

火縄銃・短筒（それぞれ、火縄に火が付いた装填済みの絵つき）と、弾3種（鉄砲弾・焼夷弾・散弾）を追加しています。絵とモデルは `python3 tools/make_guns.py` で作り直せます（`--preview` で見本）。

| モデル名（`hnmt:gun/<名前>`） | 品 | 持ち方 |
|---|---|---|
| `matchlock` `matchlock_loaded` | 火縄銃（空・装填済み） | 道具と同じ（`item/handheld`） |
| `tanzutsu` `tanzutsu_loaded` | 短筒（空・装填済み） | 道具と同じ（`item/handheld`） |
| `ammo_teppo` `ammo_shoidan` `ammo_sandan` | 鉄砲弾・焼夷弾・散弾 | 物のように（`item/generated`） |

統合版（Geyser）は、7種類すべてを対応づけます。元のアイテムは、火縄銃が棒、短筒がブレイズロッド、鉄砲弾が金の粒、焼夷弾がマグマクリーム、散弾が火薬です。

### 銃の音

発射（`hnmt:gun.fire`＝火縄銃、`gun.fire_short`＝短筒、`gun.fire_scatter`＝散弾）と、不発（`gun.misfire`）の音を、`assets/hnmt/sounds/gun/` に入れています。4つがすべて入っているときだけ、`pack.json` の `capabilities` に `gun-sounds-v1` が載ります。装填・火縄の消え・弾の切り替え・スコープの音は、録音がないので、パックが入っていても、バニラの音です。

音は、Ben Jaszczak・Brian Nelson・Kevin Heras・Matthew Nanney が録音した [The Free Firearm Sound Library](https://opengameart.org/content/the-free-firearm-sound-library)（CC0）の、Arisaka（火縄銃）・Ruger Single Six（短筒）・Mossberg（散弾。不発は、同じ銃の空打ちの音）の録音から切り出し、mono 44.1kHz の ogg にしています。現代の銃の実録音なので、戦国の火縄銃の音そのものではありません。

### 銃の3Dモデル

火縄銃・短筒（空・装填済み）は、手に持ったとき・身につけたときだけ、箱を組んだ3Dモデル（`assets/hnmt/models/item/gun/<名前>.json`、Blockbench で開けます）で出します。銃身は、モデルの北（-z）へ向け、八角の銃身・真鍮の帯・照星・照門・銃床・込め矢・側板・火皿・蛇杖と火縄を組んでいます。装填済みは、火縄の先が光ります（`light_emission`）。絵は、小さなタイル集 `assets/hnmt/textures/item/gun_model/atlas.png` です。`python3 tools/make_gun_models.py`（`make_guns.py` からも呼ばれます）で作り直せます。構え（display）の位置は、バニラの剣の柄と同じ手の位置に、銃の握りが来るように計算しています。

持ち物の欄・落とした物・額縁では、平らなアイコン（`<名前>_icon.json`）を使います（`items` の定義が、`display_context` で切り替えます）。統合版は、平らなアイコンのままです。装填済みの銃は、右クリックを押している間（狙っている間）、手に持った銃のモデルを隠します（`minecraft:keybind_down`。クライアント側で切り替わります）。

### 銃の狙い方の画面と、画面の演出

狙っている間の画面は、火縄銃の狙い方（銃身の上の、小さな突起の照星と照門を一直線にそろえる）の絵 `assets/hnmt/textures/misc/gun_scope.png`（1024×576、16:9）です。実物の種子島の姿に寄せて、目の高さから見た絵にしています。手前に銃床の上面（木目）と照門の板（U 字の切れ込み）、中央に八角の銃身（面ごとの光・真鍮の帯・遠くの霞）が奥へ細くなり、先に照星（真鍮の台・鉄の柱・玉）が来て、右の手前に真鍮の側板・火皿・蛇杖と、先が赤く燃える火縄が見えます。縁の外は透明で、景色が見えます。サーバーが、頭の防具の欄に、画面いっぱいの絵を持つかぶり物（equippable の camera_overlay）を着けて出します。絵が入っているときだけ、`capabilities` に `gun-scope-v1` が載ります。

発射のフラッシュ（`gun_flash`）・不発の灰色のにじみ（`gun_smoke`）は、フォントの文字（`hnmt:gun` の `\uE010`・`\uE013`）として、一瞬のタイトルで重ねます。絵は `python3 tools/make_gun_screens.py` で作り直せます（`--preview` で見本）。フォントと4枚の絵がすべて入っているときだけ、`capabilities` に `gun-screen-v1` が載ります。Java 版でパックが入っている人だけの演出です。

## 刀の画面の演出

居合の一撃（白い斬撃の線）と妖刀の吸血（画面の周りの赤いにじみ）で、サーバーが、パックの文字を一瞬のタイトルとして画面に重ねます。絵は `assets/hnmt/textures/font/blade_slash.png`・`blade_drain.png`（512×256、透明）、文字の登録は `assets/hnmt/font/blade.json`（`\uE000` が斬撃、`\uE001` が吸血）です。絵は `python3 tools/make_blade_screens.py` で作り直せます（`--preview` で見本）。フォントと2枚の絵がすべて入っているときだけ、`pack.json` の `capabilities` に `blade-screen-v1` が載り、対応版 hnmt-core がこの演出を出します。Java 版でパックが入っている人だけの演出で、統合版・パックなしの人には出ません（世界の中の粒の演出は、パックなしでも見えます）。

音は、Ben Jaszczak と Brian Nelson が録音した [Medieval sound effects - Weapon Textures](https://opengameart.org/content/medieval-sound-effects-weapon-textures)（CC0）の、刀を抜く・しまう・振る音とサーベルを振る音から切り出し、mono 44.1kHz の ogg にしています。妖刀の音だけは、刀をゆっくり抜く録音の音程を下げて、高域を抑えた加工です。
「元のアイテム」と見た目の組が、種類ごとに重ならないようにしています。

```sh
python3 tools/make_blades.py            # 絵とモデルを書き出す
python3 tools/make_blades.py --preview  # 絵を拡大して並べる（build/blades/preview.png）
```

## クーラーボックス
魚専用の持ち運び箱（`hnmt:cooler/small`・`medium`・`large`）の見た目です。テクスチャは32x32で、輪郭と本体・蓋・氷・留め具の8色だけで描いています。モデルは直方体6〜8個の3Dで、平らなアイコン版・3D版のどちらの zip にも同じものが入ります。パックがなければ、元の樽のまま表示されます。

作り直すとき（Blender 4以降。検証は5.2.3）:
```sh
blender --background --factory-startup --python tools/blender_coolers.py -- --render
python3 -m unittest discover -s tools -p 'test_blender_coolers.py'
```
`build/cooler/` に、プレビュー（`preview.png`）と、置き換え用のファイルが出ます。ゲーム内での見え方は未確認です。

## 統合版（Geyser）

統合版のプレイヤーには、Java 版のパックは送られません。かわりに、3Dモデルのある品を、統合版用のパックと Geyser の対応づけに直して、リリースに付けます。

| ファイル | 置き先（Geyser のフォルダの中） | 内容 |
| --- | --- | --- |
| `hnmt-bedrock.mcpack` | `packs/` | 統合版用のパック（ジオメトリ・attachable・アニメーション・アイコン） |
| `hnmt.json` | `custom_mappings/` | `item_model` と、統合版のアイテムの対応づけ（カスタムアイテム API の形式2）。RTPのタイル36枚（`hnmt:rtp_*`）を含む |
| `hnmt_blocks.json` | `custom_mappings/` | カスタムブロックの対応づけ（形式1）。精米機を、見せかけのブロックの状態に結ぶ |
| `bedrock.json` | （置かない） | 更新の情報。置くファイルの名前・置き先・URL・SHA-1 |

### 対象
- 魚12・餌4・料理32・クーラーボックス3・ご飯・いくら・まな板・稲の苗・刈った稲・炊く前の米・精米機の、**58品**。田んぼに立つ稲（`rice/plant_*`）は、世界に出す表示用で、統合版で見えるかが未確認なので入れません。
- 町メニュー（`hnmt-townymenu`）のアイコン48種類も含めます。上の58品と合わせて、対応表は**106品**です。アイコンごとの元のアイテムは `tools/menu_icons.json` に定義し、`tools/bedrock_bases.json` と町メニュー側の定義を揃えています。
- **釣竿は入れません。** 統合版では、釣竿をカスタムアイテムにすると、釣りボタンが出ず、手に持つ向きも反転するためです。ふつうの釣竿のままです。

### 町メニューのアイコン

`hnmt.json` と `hnmt-bedrock.mcpack` を、同じビルドから組にして更新します。
町メニューも、アイコンごとに元のアイテムを統一した版を使います。
サーバーを停止してから差し替え、Geyserを再起動してください。

2026-10-24にPaper 1.21.11とGeyser-Spigot 2.12.0-SNAPSHOTの検証環境で、106品の対応表を読み込み、`Registered 107 custom items` を確認しました。106品は対応表の対象数、107個はこの検証環境でGeyserが報告した登録総数です。
Java版のbotで、実際の町メニューから届くモデルと元のアイテムが、配置したGeyser対応表に一致することも確認しました。
**2026-10-24にユーザーが統合版テクスチャの表示を確認しました。** 文字の読みやすさとタッチ操作全体は、この報告とは分けて未確認として残します。

### 精米機とまな板のカスタムブロック
田んぼの稲は、統合版の人には、サーバーが小麦のブロックを見せかけで送ります（パックは関係しません）。精米機とまな板は、Java 版では**土台のブロックを置き換えた見た目**で、統合版には `ItemDisplay` がないので、**土台のブロックそのものを、カスタムブロックに置き換えます。**

- 土台は、どちらも**石化したオークのハーフブロック**です（ふだん使われないので、ほかの建築に影響しません）。**精米機は下半分**（`type=bottom`）、**まな板は2段**（`type=double`）で、状態で分かれます。アイテムの元も、このブロックです（`tools/bedrock_bases.json` の `rice/mill` と `board`）。
- 対応づけは `tools/bedrock_blocks.json`（アイテムID → `java_block`・`state`・`slab_height`・`display_name`・（`model`））です。`java_block` は、アイテムの元のブロックと同じにしてください（テストで確かめています）。同じ Java のブロックの、別の状態に、別のブロックを結べます。**同じ状態を2つのブロックが使うことはできません。**
- 形は、Java 版のモデルから作ります。精米機は、ハーフブロックの上に立つので、ブロックの高さ 16 に収まるよう、モデルの縦だけを縮めます（`slab_height` が 8）。まな板は、台の上にまな板と包丁が乗ったブロック1個ぶんのモデル（`model` に `block/board`、`slab_height` が 0 でハーフブロックを足さない）です。
- 一度、サーバーが別のブロックの状態を、統合版の人にだけ見せかけで送る方式を試しましたが、**統合版で壊せませんでした**。Geyser は壊す処理を、サーバー上の本物のブロックで進めるので、見せかけと食い違うためです。いまは、本物の土台を置き換える形にしています。
- Java 版では、石化したオークのハーフブロックが、オークの板の見た目になるので、`assets/minecraft/blockstates/petrified_oak_slab.json` で、下半分はなめらかな石（精米機の土台）、2段は `hnmt:block/board`（まな板）にしています。パックを入れていない人は、オークの板の見た目の土台になります。
- まな板のブロックの絵は `tools/make_board_block.py`（16px の絵と座標）で作り、`tools/blockbench_board.cjs` で Blockbench 本体から書き出します（編集元は `blockbench/board/board.bbmodel`、モデルは `assets/hnmt/models/block/board.json`、絵は `assets/hnmt/textures/block/board.png`）。
- ブロックのジオメトリの名前は、アイテム用（`geometry.hnmt_<名前>`）と別（`geometry.hnmt_block_<名前>`）にしてください。同じだと、手に持った品が消えます（テストで確かめています）。

### 自動で置く
hnmt-core のリポジトリの `geyserpacks/`（`hnmt-geyserpacks.jar`）が、`bedrock.json` を取って、Geyser のフォルダに置きます。Paper（Geyser-Spigot）と Velocity（Geyser-Velocity）の両方で動きます。置いたあとは、**Geyser の再起動で反映**されます。

### 作り方
```sh
python3 tools/make_bedrock.py . build/bedrock v0.1.0     # パックと対応づけ
python3 tools/make_bedrock_manifest.py v0.1.0 build/bedrock   # bedrock.json
python3 -m unittest discover -s tools -p 'test_make_bedrock*.py'
```
- 変換は `tools/make_bedrock.py` です。Java 版の直方体（`elements`）を、統合版の `cube` に直します。x 軸を逆向きにし、上と下の面の UV を入れ替え、回転は x 軸の角度の向きを逆にします（Geyser の変換 mod Rainbow と同じ規則）。
- 元の Java のアイテム（魚は `minecraft:tropical_fish` など）の表は `tools/bedrock_bases.json` です。hnmt-core の `config.yml` の `base`（魚の段階・餌・料理の種類）と、コードの定数から作ります。**hnmt-core 側で元のアイテムを変えたら、この表も直します。** hnmt-core のテスト（`BedrockBasesTest`）が、食い違いを見つけます。そのときは、この表を直して新しいタグを打ち、テストの写し（`src/test/resources/bedrock_bases.json`）も同じに直します。
- Geyser は、起動のときにしかファイルを読みません。

### 向きの決め方
- 一人称の回転は、Rainbow の式ではなく、**実機の統合版で見比べて決めた式**（回転 = `[-ry, rz, rx]`）です。Rainbow の式のままだと、尻尾か真正面を向きました。
- 三人称と、頭に乗せたときは、Rainbow の式のままで、**まだ実機で見比べていません。**

### 確認したこと・未確認
- 変換・パック・対応づけの構造は、単体テストで確かめています。統合版の端末で、持ち物の中の絵と、一人称の見た目を確かめました（品によっては、未確認）。
- 未確認: 三人称、頭に乗せたとき、床に落ちたとき、額縁、Velocity での動き。

## 2つの版
- **平らなアイコン版**（`hnmt-textures-flat.zip`）: バニラの魚と同じ見せ方。
- **3D版**（`hnmt-textures.zip`）: 魚は、胴の断面を楕円にして、背と腹に向かって薄くなる丸みを付けています（魚1匹あたり直方体は80〜120個）。餌・米・いくらは、正面が2Dの絵のままで、奥行きは後ろへ伸びる輪切りです。料理32品は、底・側面・縁のある器と、ご飯・具材・薬味を別々の直方体で組み、1品1枚の32×32テクスチャを使います。料理にはJava版で対応するY軸22.5度・45度の回転があり、統合版への変換は未検証です。釣竿は、3D版でも、平らなアイコンのままです（竿は細く、立体にすると不自然になるため）。上面・下面・端の面は、輪郭の暗い線を除いた中身の色です。

## 料理の3Dモデルを編集する

Blockbenchで `blockbench/dish/<ID>.bbmodel` を開きます。
形式は **Java Block/Item** です。器・料理・薬味は `Vessel`・`Food`・`Garnish` のグループに分けています。
テクスチャはプロジェクトに埋め込んでいるため、画像ファイルを探さずに編集を始められます。

PNGを書き出す先は `assets/hnmt/textures/item/dish3d/<ID>.png`、
Block/Item Modelを書き出す先は `models3d/dish/<ID>.json` です。
既存の `textures/item/dish` と `models/item/dish` は2D版なので、上書きしないでください。

制作と書き出しはBlockbench Web 5.2.2で確認しました。
丼は空洞のある八角形の器、皿は浅い縁と高台がある器です。
いくらは段差のある粒、握りはご飯の山と端の薄いネタ、刺身は重ねた切り身として作っています。
曲面メッシュは使わず、Minecraftの直方体と対応角度の回転で形を近づけています。

座標から再生成する場合は、次のコマンドを使います。生成済みファイルへの手動編集は上書きされるので、先に保存・コミットしてください。

```sh
python3 tools/make_food_models.py
```

Blockbench本体で編集元・JSON・プレビューを再書き出しする場合は、Node.jsとPlaywrightが必要です。
作業用の依存関係は配布パックに入りません。Web版に接続できる環境で実行してください。

```sh
npm install --prefix build/blockbench-tools playwright
build/blockbench-tools/node_modules/.bin/playwright install chromium
PLAYWRIGHT_MODULE="$(pwd)/build/blockbench-tools/node_modules/playwright" \
  node tools/blockbench_food.cjs
python3 tools/make_food_models.py --review
python3 -m unittest discover -s tools -p test_food_models.py
sh tools/build_zip.sh
python3 tools/verify_pack.py
```

個別プレビューと32品の一覧は `build/food3d/` に出力します。
ゲーム内のGUI・手持ち表示と、Geyserでの表示は未検証です。

## zip を作る
```sh
sh tools/build_zip.sh        # 3D版（hnmt-textures.zip）
sh tools/build_zip.sh flat   # 平らなアイコン版（hnmt-textures-flat.zip）
```
`build/` に zip ができ（Git には入れません）、SHA-1 が表示されます。リリース用の `pack.json` は、`python3 tools/make_manifest.py v0.1.0` で作れます（タグは、実際のリリースで、自動で付きます）。3D版のモデルは `models3d` にあるので、Blender は要りません。

## サーバーへ配る（手動）
プラグインを使わずに配るときは、zip を、サーバーから直接ダウンロードできる URL に置き、`server.properties` に設定します。
```properties
resource-pack=<zip の URL>
resource-pack-sha1=<build_zip.sh が表示した SHA-1>
require-resource-pack=false
```
パックを更新したら、SHA-1 も必ず更新してください（プレイヤーのキャッシュが古いままになります）。

## 作り直す（開発者向け）

Python 3とPillow、プレビューにはBlenderを使用します。検証環境はBlender 5.2.3です。

```sh
python3 -m venv build/venv
build/venv/bin/pip install -r tools/requirements.txt
build/venv/bin/python tools/make_fish_art.py
build/venv/bin/python tools/make_textures.py
build/venv/bin/python tools/make_rods.py
build/venv/bin/python tools/make_bait_art.py
build/venv/bin/python tools/make_food_art.py
build/venv/bin/python tools/make_pack.py
build/venv/bin/python tools/make_models.py
/Applications/Blender.app/Contents/MacOS/Blender --background --python tools/blender_preview.py
build/venv/bin/python tools/make_3d_sheet.py
sh tools/build_zip.sh
sh tools/build_zip.sh flat
build/venv/bin/python tools/verify_pack.py
```

`make_models.py`はBlenderを使わず、テクスチャ1枚と軸に沿った直方体だけでJSONを作ります。
魚は16〜32個以内に制限し、モデル座標・UV・参照先・通常と投げた状態の違いを`verify_pack.py`で検査します。
既存の`blender_fish3d.py`・`blender_rod3d.py`・`blender_bait3d.py`は分類ごとの再生成とプレビュー用です。
これらは`python3`からPillowを読み込める環境で実行してください。

一覧画像は`build/`、全72種類の個別プレビューは`build/preview3d/`へ出力します。
制作物とプレビューはゲーム内検証の代わりにはなりません。Geyser/Rainbowでの変換、
ゲーム内の手持ち角度・額縁・GUIでの表示、料理の機能との接続は未検証です。

## 稲の長押し収穫用の対応情報

全方向が `false` の `sculk_vein` だけを、衝突のない操作対象の不可視モデルへ割り当てます。通常のスカルクヴェインの各面と、既存の稲モデルは変更しません。

`make_manifest.py` は実際のZIPに対応資産がある場合だけ、`pack.json` の `capabilities` に `rice-held-harvest-v1` を追加します。対応版hnmt-coreは、この情報とプレイヤーの読み込み成功を確認してからJava版の長押し収穫を有効にします。パックを先に配布し、対応版hnmt-coreを導入してください。古いパックや手動導入のみの場合は、従来のクリック操作を使います。

自動検査は割り当てとZIPの内容を確認します。ゲーム内での透明性・歩行・長押し操作は、実クライアントで別途確認してください。

## ご飯の食用化との互換性

対応版hnmt-coreではご飯の元アイテムが `cooked_cod` になります。モデル名 `hnmt:rice` と見た目は同じです。更新前のご飯はプラグインが識別情報を保ったまま変換します。

統合版では `tools/bedrock_bases.json` から生成した新しい `hnmt.json` を先に配置し、Geyserを再起動してから対応版hnmt-coreを導入してください。元アイテムを食料に揃えることで、ご飯にも通常の食事操作が使えます。Java版のモデル・テクスチャ画像の変更はありません。

## 銃の一人称の腕
手に持った銃には、本人のスキンの腕が出ます（hnmt-gun 1.3.0 以降が、銃に持ち主の見た目を付けます）。本人の頭を細長く描き、シェーダー（`core/entity`）でスキンの腕の位置を読ませています。

シェーダーは Minecraft の版ごとに書き方が違い、別の版のもので上書きすると**パック全体の読み込みに失敗します**。そのため、腕の定義とシェーダーは版ごとの overlay にだけ置いています。ほかの版には届かず、腕が出ないだけです。

| overlay | Minecraft |
|---|---|
| `arm_75` | 1.21.11 |
| `arm_84` | 26.1〜26.1.2 |
| `arm_88` | 26.2 |
| `arm_97` | 26.3 |

- overlay の中身は手で直さず、公式クライアントの jar から作ります: `python3 tools/make_arm_overlays.py <各版の client.jar>`。版を足すときは `pack.mcmeta` と `tools/test_gun_arms.py` も合わせます。
- 腕の処理は `make_arm_overlays.py` の `FUNCTIONS` です。ASCII の文字だけで書きます。値は面の「縦÷横」（前と後ろ、左右、上下の順）で、`make_gun_models.py` の `ARM_SHAPES` と合わせます。
- シェーダー MOD を使う人には、正しく出ないことがあります。統合版には出ません。覗き込みの画面には出ません。
- **どの版でも、ゲーム内の見え方はまだ確認していません。**
