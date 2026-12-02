"""銃の三人称の持ち位置の検査。握りが、剣を握った手の位置に来ていること。"""
import json
import unittest
from artwork import PACK
import make_gun_models as m


class GunThirdPersonTest(unittest.TestCase):
    def test_握りが剣を握った手の位置に来る(self):
        hand = m.sword_hand_third_person()
        for gun, (grip, scale) in m.GRIPS.items():
            for suffix in ('', '_loaded', '_aim'):
                path = PACK / 'assets/hnmt/models/item/gun' / (gun + suffix + '.json')
                if not path.exists():
                    continue
                display = json.loads(path.read_text())['display']
                for side in ('thirdperson_righthand', 'thirdperson_lefthand'):
                    t = display[side]
                    self.assertEqual([0, 0, 0], t['rotation'])
                    grip_in_display = [t['translation'][i] + t['scale'][i] * (grip[i] - 8) for i in range(3)]
                    for i in range(3):
                        self.assertAlmostEqual(hand[i], grip_in_display[i], delta=0.02, msg=path.name + ' ' + side)

    def test_手の位置は柄の端ではなく鍔の近く(self):
        # 柄の端（-6）に合わせると、銃が手から約3ドット離れて浮いた
        self.assertEqual((-3.5, -3.5, 0), m.SWORD_HAND_POINT)
        pommel = m.apply(m.rot(0, -90, 55), (-6, -6, 0))
        hand = m.apply(m.rot(0, -90, 55), m.SWORD_HAND_POINT)
        distance = sum((hand[i] - pommel[i]) ** 2 for i in range(3)) ** 0.5 * 0.85
        self.assertGreater(distance, 2.5)
        self.assertLess(distance, 3.5)


if __name__ == '__main__':
    unittest.main()
