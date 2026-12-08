"""一人称の腕の検査。腕は版ごとの overlay にだけ入れ、対象外の版には銃だけが届くことと、
どの版のシェーダーも同じ腕の処理を持つことを確かめる。"""
import json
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
                self.assertEqual(2 if name.startswith('matchlock') else 1, len(arms), name)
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

    def test_腕の形の比はシェーダーの目印と同じ(self):
        found = re.findall(r'HNMT_(RIGHT|LEFT)_ARM = vec3\(([\d.]+), ([\d.]+), ([\d.]+)\)', overlays.FUNCTIONS)
        signatures = {side.lower(): tuple(map(float, values)) for side, *values in found}
        for side, (sx, sy, sz) in models.ARM_SHAPES.items():
            for expected, actual in zip(signatures[side], (sy / sx, sy / sz, sz / sx)):
                self.assertAlmostEqual(expected, actual, delta=expected * 0.002)
                self.assertGreater(abs(expected - 1), 0.1)   # ふつうの頭と見分けられる


if __name__ == '__main__':
    unittest.main()
