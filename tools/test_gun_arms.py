"""一人称の腕の検査。腕は版ごとの overlay にだけ入れ、対象外の版には銃だけが届くことと、
どの版のシェーダーも同じ腕の処理を持つことを確かめる。"""
import itertools
import json
import math
import re
import unittest

from artwork import PACK
import make_arm_overlays as overlays
import make_gun_models as models
import make_guns

GUNS = ('matchlock', 'matchlock_loaded', 'tanzutsu', 'tanzutsu_loaded')
# 対象の版のリソースパック形式: 1.21.11、26.1〜26.1.2、26.2、26.3
FORMATS = (75, 84, 88, 97)


def specials(node):
    if isinstance(node, dict):
        if node.get('type') == 'minecraft:special':
            yield node
        for value in node.values():
            yield from specials(value)
    elif isinstance(node, list):
        for value in node:
            yield from specials(value)


def read(path):
    return json.loads(path.read_text())


class GunArmTest(unittest.TestCase):
    def test_版ごとのoverlayを宣言している(self):
        meta = read(PACK / 'pack.mcmeta')
        self.assertEqual((75, 97), (meta['pack']['min_format'], meta['pack']['max_format']))
        self.assertEqual([{'directory': 'arm_%d' % f, 'min_format': f, 'max_format': f} for f in FORMATS], meta['overlays']['entries'])

    def test_土台には腕もシェーダーもない(self):
        self.assertFalse((PACK / 'assets/minecraft/shaders').exists())
        self.assertFalse((PACK / 'assets/hnmt/models/item/gun/arm').exists())
        for name in GUNS:
            definition = read(PACK / 'assets/hnmt/items/gun' / (name + '.json'))
            self.assertEqual(make_guns.item_definition(name, 'gun'), definition, name)
            self.assertEqual([], list(specials(definition)), name)

    def test_腕は持ち主の見た目があるときだけ出る(self):
        for fmt in FORMATS:
            root = PACK / ('arm_%d' % fmt) / 'assets/hnmt'
            for name in GUNS:
                definition = read(root / 'items/gun' / (name + '.json'))
                self.assertIn('"component": "minecraft:profile"', json.dumps(definition))
                arms = list(specials(definition))
                # 左腕1本で銃の前の方を下から支える（2026-12-08 運営）
                # 腕の細さは、hnmt-gun が銃に付けるフラグで選ぶ（スキンの絵からは推し量れない）
                gun = name.replace('_loaded', '')
                self.assertEqual(['hnmt:item/gun/arm/%s_%s' % (gun, shape) for shape in ('slim', 'left')], [a['base'] for a in arms], name)
                self.assertIn('"property": "minecraft:custom_model_data", "index": 0, "on_true"', json.dumps(definition))
                for arm in arms:
                    self.assertEqual('minecraft:player_head', arm['model']['type'])
                    # 26.1 から、頭の位置はアイテムの定義で指定する
                    self.assertEqual(fmt >= 84, 'transformation' in arm, '%d %s' % (fmt, name))
                    self.assertTrue((root / 'models' / (arm['base'].split(':')[1] + '.json')).exists())

    def test_どの版も同じ腕の処理を持つASCIIのシェーダー(self):
        for fmt in FORMATS:
            core = PACK / ('arm_%d' % fmt) / 'assets/minecraft/shaders/core'
            fsh = (core / 'entity.fsh').read_text(encoding='ascii')
            vsh = (core / 'entity.vsh').read_text(encoding='ascii')
            self.assertIn(overlays.FUNCTIONS, fsh)
            self.assertIn('hnmtArmCoord(texCoord0', fsh)
            self.assertNotIn('texture(Sampler0, texCoord0);', fsh)
            self.assertIn('hnmtPosition = (ModelViewMat * vec4(Position, 1.0)).xyz;', vsh)

    def arm_displays(self):
        for gun, sides in models.ARMS.items():
            for side in sides + ('slim',):
                yield '%s %s' % (gun, side), read(PACK / 'arm_75/assets/hnmt/models/item/gun/arm' / ('%s_%s.json' % (gun, side)))['display']

    def test_左利きは右利きの鏡写しになる(self):
        # クライアントは左手持ちのとき、移動の x と回転の y・z の符号を自分で反転する。定義は右手と同じ値にする
        for name, display in self.arm_displays():
            self.assertEqual(display['firstperson_righthand'], display['firstperson_lefthand'], name)

    def test_腕は太すぎずカメラに近づきすぎない(self):
        # 近いと、画面の下で大きな一色の塊になる（2026-12-08 の実機）。手の描画の原点はカメラから奥へ 0.72
        for name, display in self.arm_displays():
            transform = display['firstperson_righthand']
            x, _, z = map(math.radians, transform['rotation'])
            for corner in itertools.product((4, 12), (0, 8), (4, 12)):
                a, b, c = (transform['scale'][i] * (corner[i] - 8) for i in range(3))
                b = a * math.sin(z) + b * math.cos(z)                       # 先に Z、次に X で回したときの奥行き
                depth = 0.72 - (transform['translation'][2] + b * math.sin(x) + c * math.cos(x)) / 16
                self.assertGreater(depth, 0.4, '%s %s' % (name, corner))
            self.assertLess(8 * transform['scale'][0] / 16, 0.22, name)     # バニラの腕（0.25）より細く

    def test_左手に持った銃も右手の鏡写しになる(self):
        # 銃の向きが鏡写しでないと、左利きの人だけ腕が銃から離れる
        for name in GUNS:
            display = read(PACK / 'assets/hnmt/models/item/gun' / (name + '.json'))['display']
            self.assertEqual(display['firstperson_righthand'], display['firstperson_lefthand'], name)

    def test_腕の形の比はシェーダーの目印と同じ(self):
        found = re.findall(r'HNMT_(RIGHT|LEFT|SLIM)_ARM = vec3\(([\d.]+), ([\d.]+), ([\d.]+)\)', overlays.FUNCTIONS)
        signatures = {side.lower(): tuple(map(float, values)) for side, *values in found}
        self.assertEqual(set(models.ARM_SHAPES), set(signatures))
        # 同じ面の値が近いと、別の形と取り違える
        for values in zip(*signatures.values()):
            for a, b in itertools.combinations(values, 2):
                self.assertGreater(abs(a / b - 1), 0.04)
        for side, (sx, sy, sz) in models.ARM_SHAPES.items():
            for expected, actual in zip(signatures[side], (sy / sx, sy / sz, sz / sx)):
                self.assertAlmostEqual(expected, actual, delta=expected * 0.002)
                self.assertGreater(abs(expected - 1), 0.1)   # ふつうの頭と見分けられる


if __name__ == '__main__':
    unittest.main()
