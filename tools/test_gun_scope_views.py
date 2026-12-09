"""銃ごとのスコープ画面の検査。銃の種類ごとに絵があり、全部そろっているときだけ目印 gun-scope-v2 が載ること。"""
import io
import unittest
import zipfile
from pathlib import Path

from PIL import Image

import make_gun_screens
import make_manifest

ROOT = Path(__file__).resolve().parents[1]
MISC = ROOT / 'assets/hnmt/textures/misc'


def view(gun):
    return Image.open(MISC / ('gun_scope_%s.png' % gun)).convert('RGBA')


def packed(drop=None, empty=None):
    out = io.BytesIO()
    names = ['assets/hnmt/textures/misc/gun_scope.png'] + ['assets/hnmt/textures/misc/gun_scope_%s.png' % g for g in make_manifest.GUN_SCOPE_IDS]
    with zipfile.ZipFile(out, 'w') as z:
        for name in names:
            if name == drop: continue
            z.writestr(name, b'' if name == empty else (ROOT / name).read_bytes())
    return out.getvalue()


class GunScopeViewTests(unittest.TestCase):
    def test_銃の種類ごとに絵がある(self):
        self.assertEqual(('matchlock', 'tanzutsu'), make_manifest.GUN_SCOPE_IDS)
        for gun in make_manifest.GUN_SCOPE_IDS:
            image = view(gun)
            self.assertEqual((1024, 576), image.size, gun)
            for corner in ((2, 2), (1021, 2), (200, 300), (800, 200)):
                self.assertEqual(0, image.getpixel(corner)[3], '%s: 周りは透明（景色が見える）' % gun)
            opaque = sum(1 for p in image.getdata() if p[3] > 200)
            self.assertLess(opaque / (1024 * 576), 0.35, '%s: 視界の大半は覆わない' % gun)
            self.assertEqual(255, image.getpixel((512, 560))[3], '%s: 下の中央に銃が見える' % gun)

    def test_火縄銃の絵は今までの共通の絵のまま(self):
        # 目印 v2 のないパックと同じ見た目を保つ
        self.assertEqual(Image.open(MISC / 'gun_scope.png').convert('RGBA').tobytes(), view('matchlock').tobytes())

    def test_短筒の絵は火縄銃と違い短い銃の姿をしている(self):
        matchlock, tanzutsu = view('matchlock'), view('tanzutsu')
        self.assertNotEqual(matchlock.tobytes(), tanzutsu.tobytes())

        def muzzle_top(image):   # 画面の中央の列で、最初に絵が始まる高さ（銃口側の先）
            return next(y for y in range(576) if image.getpixel((512, y))[3] > 0)

        self.assertGreater(muzzle_top(tanzutsu), muzzle_top(matchlock) + 40, '短筒は銃身が短く、先が手前に来る')

    def test_絵は作り方から再現できる(self):
        for gun in make_manifest.GUN_SCOPE_IDS:
            self.assertEqual(make_gun_screens.SCOPE_VIEWS[gun]().tobytes(), view(gun).tobytes(), gun)

    def test_目印v2は全部の絵がそろっているときだけ(self):
        self.assertIn('gun-scope-v2', make_manifest.capabilities(packed()))
        for gun in make_manifest.GUN_SCOPE_IDS:
            name = 'assets/hnmt/textures/misc/gun_scope_%s.png' % gun
            self.assertNotIn('gun-scope-v2', make_manifest.capabilities(packed(drop=name)), gun)
            self.assertNotIn('gun-scope-v2', make_manifest.capabilities(packed(empty=name)), gun)
        # v1（共通の絵）は、今までどおり別に判定する
        self.assertIn('gun-scope-v1', make_manifest.capabilities(packed()))


if __name__ == '__main__':
    unittest.main()
