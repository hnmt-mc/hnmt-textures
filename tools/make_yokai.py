#!/usr/bin/env python3
"""夜の妖怪退治（hnmt-core 1.94.0〜）の、仮の見た目と鳴き声を作る。

妖怪は、バニラの mob（小鬼=ゾンビ・河童=ドラウンド・骸骨=スケルトン・大鬼=ハスク）に名前を付けただけなので、
このパックは、頭にかぶせる物（`hnmt:yokai/<ID>` の item_model）と、鳴き声（`hnmt:yokai.<ID>.<場面>`）だけを足す。
どちらも**仮の素材**（運営があとで差し替える）。差し替えるときは、同じファイル名で置き換えればよい。

使い方: python3 tools/make_yokai.py [--sounds]
  引数なし: 絵・モデル・アイテムの定義・sounds.json を作る（PIL だけ）。
  --sounds: さらに、numpy と soundfile で、鳴き声の ogg（モノラル）を作る。ogg はリポジトリに入れてあるので、作り直すときだけ。
"""

import json
import sys
import zlib
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets/hnmt'
KINDS = ('kooni', 'kappa', 'gaikotsu', 'oni')
CUES = ('ambient', 'hurt', 'death')

# 16x16 の絵を、4x4 のマスに分けて、1マス1色で塗る。面の UV は、マスを指す。
CELLS = {
    'ivory': (0, 0, (238, 230, 205)),
    'red': (1, 0, (196, 42, 42)),
    'darkred': (2, 0, (132, 24, 32)),
    'purple': (3, 0, (112, 82, 150)),
    'green': (0, 1, (74, 150, 92)),
    'lightgreen': (1, 1, (126, 204, 146)),
    'gold': (2, 1, (222, 182, 62)),
    'water': (3, 1, (86, 150, 214)),
    'bone': (0, 2, (226, 224, 214)),
    'shade': (1, 2, (150, 148, 140)),
}


def box(start, end, cell):
    cx, cy, _ = CELLS[cell]
    uv = [cx * 4, cy * 4, cx * 4 + 4, cy * 4 + 4]
    return {'from': list(start), 'to': list(end), 'faces': {side: {'uv': uv, 'texture': '#0'} for side in ('north', 'east', 'south', 'west', 'up', 'down')}}


def mirrored(start, end, cell):
    """左右対称（x を 16 で折り返した）の1本。"""
    return box((16 - end[0], start[1], start[2]), (16 - start[0], end[1], end[2]), cell)


# 頭の立方体は、モデルの座標で 0〜16。頭にかぶせる物は、その上と外に出す。
ELEMENTS = {
    # 小鬼: 紫の小さな2本の角
    'kooni': [box((3, 16, 6), (5, 19, 8), 'purple'), box((3.5, 19, 6.5), (4.5, 22, 7.5), 'purple'),
              mirrored((3, 16, 6), (5, 19, 8), 'purple'), mirrored((3.5, 19, 6.5), (4.5, 22, 7.5), 'purple')],
    # 河童: 頭の上の皿（水の入った皿）
    'kappa': [box((3, 16, 3), (13, 17, 13), 'lightgreen'), box((4, 17, 4), (12, 17.6, 12), 'water'), box((2, 15, 2), (14, 16, 14), 'green')],
    # 骸骨: 骨の冠（4本の骨の突き出し）
    'gaikotsu': [box((1, 16, 1), (15, 17, 15), 'bone'), box((1, 17, 1), (3, 22, 3), 'bone'), box((13, 17, 1), (15, 22, 3), 'bone'),
                 box((1, 17, 13), (3, 22, 15), 'bone'), box((13, 17, 13), (15, 22, 15), 'bone'), box((6, 17, 6), (10, 20, 10), 'shade')],
    # 大鬼: 赤くて大きな角と、金の輪
    'oni': [box((2, 16, 5), (5, 24, 9), 'red'), box((2.5, 24, 6), (4.5, 27, 8), 'darkred'),
            mirrored((2, 16, 5), (5, 24, 9), 'red'), mirrored((2.5, 24, 6), (4.5, 27, 8), 'darkred'), box((-0.5, 12, -0.5), (16.5, 14, 16.5), 'gold')],
}


def make_texture():
    image = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for cx, cy, color in CELLS.values():
        for x in range(cx * 4, cx * 4 + 4):
            for y in range(cy * 4, cy * 4 + 4):
                image.putpixel((x, y), color + (255,))
    path = ASSETS / 'textures/item/yokai/parts.png'
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def make_models():
    for kind in KINDS:
        write_json(ASSETS / 'models/item/yokai' / (kind + '.json'), {
            'textures': {'0': 'hnmt:item/yokai/parts', 'particle': 'hnmt:item/yokai/parts'},
            'elements': ELEMENTS[kind],
            'display': {'head': {'rotation': [0, 0, 0], 'translation': [0, 0, 0], 'scale': [1, 1, 1]},
                        'gui': {'rotation': [30, 225, 0], 'translation': [0, -3, 0], 'scale': [0.7, 0.7, 0.7]}},
        })
        write_json(ASSETS / 'items/yokai' / (kind + '.json'), {'model': {'type': 'minecraft:model', 'model': 'hnmt:item/yokai/' + kind}})


# 仮の鳴き声（numpy で作る合成音）。場面ごとに、音の高さと長さを変えて、種類の違いが聞き分けられる程度にしてある。
RATE = 44100


def wave(seconds, fn, seed=0):
    import numpy as np
    t = np.arange(int(RATE * seconds)) / RATE
    noise = np.random.default_rng(seed).uniform(-1, 1, t.size)
    out = fn(np, t, noise, seconds)
    return np.clip(out, -1, 1).astype('float32')


def tone(np, hz, t, wobble=0.0, wobble_hz=5.0):
    return np.sin(2 * np.pi * hz * t + wobble * np.sin(2 * np.pi * wobble_hz * t))


def sweep(np, start, end, t, seconds):
    """start から end へ滑る周波数の音（位相は周波数の積分）。"""
    freq = start + (end - start) * t / seconds
    return np.sin(2 * np.pi * np.cumsum(freq) / RATE)


SOUNDS = {
    # 小鬼: 低いうなり声
    ('kooni', 'ambient'): (0.9, lambda np, t, n, d: (0.55 * tone(np, 140, t, 5, 5) + 0.12 * tone(np, 210, t)) * (1 - t / d)),
    ('kooni', 'hurt'): (0.3, lambda np, t, n, d: 0.6 * sweep(np, 340, 180, t, d) * (1 - t / d)),
    ('kooni', 'death'): (1.0, lambda np, t, n, d: 0.6 * sweep(np, 220, 60, t, d) * (1 - t / d)),
    # 河童: 水っぽいゲロゲロ（周波数が揺れる短い音を2回）
    ('kappa', 'ambient'): (0.8, lambda np, t, n, d: 0.5 * tone(np, 300, t, 4, 14) * (np.mod(t, 0.4) < 0.22) * (1 - np.mod(t, 0.4) / 0.22)),
    ('kappa', 'hurt'): (0.25, lambda np, t, n, d: 0.55 * sweep(np, 520, 820, t, d) * (1 - t / d)),
    ('kappa', 'death'): (0.9, lambda np, t, n, d: 0.5 * np.sin(2 * np.pi * np.cumsum(420 - 330 * t / d + 40 * np.sin(2 * np.pi * 18 * t)) / RATE) * (1 - t / d)),
    # 骸骨: 骨のぶつかる乾いた音（雑音の断続）
    ('gaikotsu', 'ambient'): (0.7, lambda np, t, n, d: 0.5 * n * (np.mod(t, 0.12) < 0.03) * (1 - t / d)),
    ('gaikotsu', 'hurt'): (0.18, lambda np, t, n, d: 0.7 * n * (1 - t / d)),
    ('gaikotsu', 'death'): (1.1, lambda np, t, n, d: 0.55 * n * (np.mod(t, 0.09) < 0.04) * (1 - t / d)),
    # 大鬼: 太くて低い咆哮
    ('oni', 'ambient'): (1.2, lambda np, t, n, d: (0.6 * tone(np, 70, t, 8, 3) + 0.15 * n) * np.sin(np.pi * t / d)),
    ('oni', 'hurt'): (0.4, lambda np, t, n, d: 0.65 * sweep(np, 120, 20, t, d) * (1 - t / d)),
    ('oni', 'death'): (1.4, lambda np, t, n, d: 0.65 * sweep(np, 90, 30, t, d) * (1 - t / d)),
}


def make_sounds():
    import soundfile
    for (kind, cue), (seconds, fn) in SOUNDS.items():
        out = ASSETS / 'sounds/yokai' / ('%s_%s.ogg' % (kind, cue))
        out.parent.mkdir(parents=True, exist_ok=True)
        # モノラルの Ogg Vorbis（位置のある音にするため。ステレオだと、位置が付かない）。
        soundfile.write(str(out), wave(seconds, fn, seed=zlib.crc32(('%s_%s' % (kind, cue)).encode())), RATE, format='OGG', subtype='VORBIS')


def update_sound_events():
    path = ASSETS / 'sounds.json'
    events = json.loads(path.read_text(encoding='utf-8'))
    for kind in KINDS:
        for cue in CUES:
            events['yokai.%s.%s' % (kind, cue)] = {'sounds': [{'name': 'hnmt:yokai/%s_%s' % (kind, cue), 'volume': 1.0}]}
    write_json(path, events)


if __name__ == '__main__':
    make_texture()
    make_models()
    update_sound_events()
    if '--sounds' in sys.argv:
        make_sounds()
