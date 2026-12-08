"""一人称の腕の検査。銃の定義が本人の頭の描画を腕の形で足していることと、形の比がシェーダーの目印と一致することを確かめる。"""
import json
import re
import unittest

from artwork import PACK
import make_gun_models as models
import make_guns

ASSETS = PACK / 'assets'
GUNS = ('matchlock', 'matchlock_loaded', 'tanzutsu', 'tanzutsu_loaded')


def specials(node):
    if isinstance(node, dict):
        if node.get('type') == 'minecraft:special':
            yield node
        for value in node.values():
            yield from specials(value)
    elif isinstance(node, list):
        for value in node:
            yield from specials(value)


def shader_signatures():
    text = (ASSETS / 'minecraft/shaders/core/entity.fsh').read_text()
    found = re.findall(r'HNMT_(RIGHT|LEFT)_ARM = vec3\(([\d.]+), ([\d.]+), ([\d.]+)\)', text)
    return {side.lower(): tuple(float(v) for v in values) for side, *values in found}


class GunArmTest(unittest.TestCase):
    def definition(self, name):
        return json.loads((ASSETS / 'hnmt/items/gun' / (name + '.json')).read_text())

    def test_定義は生成した内容と一致する(self):
        for name in GUNS:
            self.assertEqual(make_guns.item_definition(name, 'gun'), self.definition(name), name)

    def test_腕は一人称で持ち主の見た目があるときだけ出る(self):
        for name in GUNS:
            text = json.dumps(self.definition(name))
            self.assertIn('minecraft:has_component', text, name)
            self.assertIn('minecraft:profile', text, name)
            arms = list(specials(self.definition(name)))
            self.assertEqual(2 if name.startswith('matchlock') else 1, len(arms), name)
            for arm in arms:
                self.assertEqual('minecraft:player_head', arm['model']['type'])
                path = ASSETS / 'hnmt/models' / (arm['base'].split(':')[1] + '.json')
                self.assertEqual({'firstperson_righthand', 'firstperson_lefthand'}, set(json.loads(path.read_text())['display']))

    def test_腕の形の比はシェーダーの目印と同じ(self):
        signatures = shader_signatures()
        self.assertEqual({'right', 'left'}, set(signatures))
        for path in (ASSETS / 'hnmt/models/item/gun/arm').glob('*.json'):
            side = path.stem.rsplit('_', 1)[1]
            for transform in json.loads(path.read_text())['display'].values():
                sx, sy, sz = transform['scale']
                for expected, actual in zip(signatures[side], (sy / sx, sy / sz, sz / sx)):
                    self.assertAlmostEqual(expected, actual, delta=expected * 0.002, msg=path.name)
                self.assertTrue(all(abs(v) <= 80 for v in transform['translation']))
                self.assertTrue(all(0 < v <= 4 for v in transform['scale']))

    def test_シェーダーはASCIIの文字だけ(self):
        # GLSL 3.30 のソースは ASCII が前提。コメントでも、環境によって読み込みに失敗する
        for path in (ASSETS / 'minecraft/shaders').rglob('*.?sh'):
            self.assertTrue(path.read_bytes().isascii(), path.name)

    def test_ふつうの頭とは見分けられる(self):
        for signature in shader_signatures().values():
            for ratio in signature:
                self.assertGreater(abs(ratio - 1), 0.1)


if __name__ == '__main__':
    unittest.main()
