import io
import json
import unittest
import zipfile
from pathlib import Path

import make_manifest

ROOT = Path(__file__).resolve().parents[1]
KINDS = make_manifest.YOKAI_KINDS
EVENTS = make_manifest.YOKAI_SOUNDS


def packed(drop=None, empty=None):
    paths = [ROOT / 'assets/hnmt/sounds.json', ROOT / 'assets/hnmt/textures/item/yokai/parts.png',
             *sorted((ROOT / 'assets/hnmt/sounds/yokai').glob('*.ogg')),
             *sorted((ROOT / 'assets/hnmt/items/yokai').glob('*.json')), *sorted((ROOT / 'assets/hnmt/models/item/yokai').glob('*.json'))]
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w') as z:
        for path in paths:
            name = str(path.relative_to(ROOT))
            if name == drop: continue
            z.writestr(name, b'' if name == empty else path.read_bytes())
    return out.getvalue()


class YokaiAssetTests(unittest.TestCase):
    def test_every_cue_points_at_an_existing_mono_vorbis_file(self):
        events = json.loads((ROOT / 'assets/hnmt/sounds.json').read_text())
        self.assertEqual(len(EVENTS), 12)
        for event in EVENTS:
            self.assertTrue(events[event]['sounds'], event)
            for entry in events[event]['sounds']:
                namespace, name = entry['name'].split(':')
                self.assertEqual(namespace, 'hnmt')
                data = (ROOT / 'assets/hnmt/sounds' / (name + '.ogg')).read_bytes()
                self.assertEqual(data[:4], b'OggS', name)
                self.assertIn(b'vorbis', data[:200], name)
                self.assertGreater(len(data), 1000, name)
                # Vorbis の識別ヘッダ（先頭の 'vorbis' の後ろ）: 版（4バイト）のあと、チャンネル数（1バイト）。位置のある音にするため、モノラル。
                at = data.index(b'\x01vorbis') + len(b'\x01vorbis')
                self.assertEqual(data[at + 4], 1, name + ' はモノラルにしてください')

    def test_every_kind_has_an_item_a_model_and_the_shared_texture(self):
        self.assertTrue((ROOT / 'assets/hnmt/textures/item/yokai/parts.png').stat().st_size > 0)
        for kind in KINDS:
            item = json.loads((ROOT / 'assets/hnmt/items/yokai' / (kind + '.json')).read_text())
            self.assertEqual(item['model']['model'], 'hnmt:item/yokai/' + kind)
            model = json.loads((ROOT / 'assets/hnmt/models/item/yokai' / (kind + '.json')).read_text())
            self.assertTrue(model['elements'], kind)
            self.assertIn('head', model['display'], kind)
            self.assertEqual(model['textures']['0'], 'hnmt:item/yokai/parts')

    def test_every_face_uv_stays_inside_the_16x16_texture(self):
        for kind in KINDS:
            model = json.loads((ROOT / 'assets/hnmt/models/item/yokai' / (kind + '.json')).read_text())
            for element in model['elements']:
                for face in element['faces'].values():
                    self.assertTrue(all(0 <= v <= 16 for v in face['uv']), kind)

    def test_the_capability_is_advertised_only_when_everything_is_in_the_zip(self):
        self.assertIn('yokai-v1', make_manifest.manifest('v0.13.0', packed())['capabilities'])
        for drop in ('assets/hnmt/sounds/yokai/oni_death.ogg', 'assets/hnmt/items/yokai/kappa.json', 'assets/hnmt/models/item/yokai/kooni.json', 'assets/hnmt/textures/item/yokai/parts.png'):
            self.assertNotIn('yokai-v1', make_manifest.manifest('v0.13.0', packed(drop=drop))['capabilities'], drop)
        self.assertNotIn('yokai-v1', make_manifest.manifest('v0.13.0', packed(empty='assets/hnmt/sounds/yokai/kooni_hurt.ogg'))['capabilities'])
        self.assertNotIn('yokai-v1', make_manifest.manifest('v0.13.0', b'not a zip')['capabilities'])


if __name__ == '__main__':
    unittest.main()
