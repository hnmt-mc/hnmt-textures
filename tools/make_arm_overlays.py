#!/usr/bin/env python3
"""銃の一人称の腕の overlay を、版ごとの公式クライアントの jar から作る。

バニラのシェーダーは版ごとに書き方が違い、別の版の写しで上書きすると、パックの読み込みに失敗する。
そのため、その版のシェーダーに腕の処理を足したものを arm_<パック形式>/ に置く。対象外の版には腕もシェーダーも届かない。

  python3 tools/make_arm_overlays.py 1.21.11.jar 26.1.jar 26.2.jar 26.3.jar

版を足すときは、jar を足して実行し、pack.mcmeta の overlays と tools/test_gun_arms.py の FORMATS を合わせる。
"""
import json
import re
import sys
import zipfile

from artwork import PACK
import make_gun_models
import make_guns

# シェーダーに足す処理。ASCII の文字だけにする。値は面の「縦÷横」（前と後ろ、左右、上下の順）で、make_gun_models.ARM_SHAPES と合わせる。
FUNCTIONS = '''
// hnmt: first-person gun arms. See README.md.
const vec3 HNMT_RIGHT_ARM = vec3(3.1915, 2.8302, 1.1277);
const vec3 HNMT_LEFT_ARM = vec3(2.8302, 3.1915, 0.8868);

bool hnmtNear(float value, float expected) {
    return abs(value / expected - 1.0) < 0.015;
}

vec2 hnmtArmCoord(vec2 coord, vec3 dx, vec3 dy, vec2 uvdx, vec2 uvdy) {
    if (textureSize(Sampler0, 0) != ivec2(64, 64)) return coord;
    vec2 texel = coord * 64.0;
    if (texel.y >= 16.0) return coord;
    bool sleeve = texel.x >= 32.0;
    vec2 head = vec2(sleeve ? texel.x - 32.0 : texel.x, texel.y);
    ivec2 face = ivec2(floor(head / 8.0));
    float det = uvdx.x * uvdy.y - uvdy.x * uvdx.y;
    if (det == 0.0) return coord;
    float along = length((dx * uvdy.y - dy * uvdx.y) / det);
    float down = length((dy * uvdx.x - dx * uvdy.x) / det);
    float ratio = down / along;
    int part = face.y == 0 ? 2 : (face.x == 1 || face.x == 3 ? 0 : 1);
    bool right = hnmtNear(ratio, HNMT_RIGHT_ARM[part]);
    if (!right && !hnmtNear(ratio, HNMT_LEFT_ARM[part])) return coord;

    float width = texelFetch(Sampler0, ivec2(54, 20), 0).a < 0.5 ? 3.0 : 4.0;
    vec2 origin = right ? vec2(40.0, sleeve ? 32.0 : 16.0) : vec2(sleeve ? 48.0 : 32.0, 48.0);
    vec4 area;
    if (face.y == 0) area = vec4(face.x == 1 ? 4.0 : 4.0 + width, 0.0, width, 4.0);
    else if (face.x == 0) area = vec4(0.0, 4.0, 4.0, 12.0);
    else if (face.x == 1) area = vec4(4.0, 4.0, width, 12.0);
    else if (face.x == 2) area = vec4(4.0 + width, 4.0, 4.0, 12.0);
    else area = vec4(8.0 + width, 4.0, width, 12.0);
    vec2 local = clamp(head / 8.0 - vec2(face), 0.001, 0.999);
    return (origin + area.xy + local * area.zw) / 64.0;
}
'''
SAMPLE = 'vec4 color = texture(Sampler0, texCoord0);'


def once(source, pattern, replacement):
    result, count = re.subn(pattern, replacement, source)
    if count != 1:
        raise SystemExit('シェーダーの形が変わっています。確かめてください: ' + pattern)
    return result


def declare(source, direction):
    """texCoord0 の宣言の後ろに、位置の受け渡しを足す。場所の番号を書く版（26.3 から）は、空いている 8 を使う。"""
    def add(match):
        layout = 'layout(location = 8) ' if match.group(2) else ''
        extra = FUNCTIONS if direction == 'in' else ''
        return '%s%s%s vec3 hnmtPosition;\n%s' % (match.group(1), layout, direction, extra)
    return once(source, r'((layout\(location = \d+\) )?%s vec2 texCoord0;\n)' % direction, add)


def patch_vertex(source):
    source = declare(source, 'out')
    return once(source, r'(\n[ \t]*texCoord0 = UV0;\n)', r'\1    hnmtPosition = (ModelViewMat * vec4(Position, 1.0)).xyz;\n')


def patch_fragment(source):
    source = declare(source, 'in')
    return once(source, re.escape(SAMPLE),
                'vec4 color = texture(Sampler0, hnmtArmCoord(texCoord0, dFdx(hnmtPosition), dFdy(hnmtPosition), dFdx(texCoord0), dFdy(texCoord0)));')


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def build(jar):
    with zipfile.ZipFile(jar) as z:
        version = json.loads(z.read('version.json'))['pack_version']
        fmt = version.get('resource_major', version.get('resource'))
        head = json.loads(z.read('assets/minecraft/items/player_head.json'))['model']
        vertex = z.read('assets/minecraft/shaders/core/entity.vsh').decode('ascii')
        fragment = z.read('assets/minecraft/shaders/core/entity.fsh').decode('ascii')
    root = PACK / ('arm_%d' % fmt) / 'assets'
    write(root / 'minecraft/shaders/core/entity.vsh', patch_vertex(vertex))
    write(root / 'minecraft/shaders/core/entity.fsh', patch_fragment(fragment))
    extra = {'transformation': head['transformation']} if 'transformation' in head else {}
    for name, holding in make_guns.GUNS:
        if holding == 'gun':
            make_guns.write_json(root / 'hnmt/items/gun' / (name + '.json'), make_guns.item_definition(name, holding, extra))
    make_guns.write_json(root / 'hnmt/items/gun/scope_arms.json', make_guns.scope_arms_definition(extra))
    for side in ('right', 'left'):
        make_guns.write_json(root / 'hnmt/models/item/gun/arm' / ('scope_%s.json' % side), make_gun_models.scope_arm_model(side))
    for gun, sides in make_gun_models.ARMS.items():
        for side in sides:
            make_guns.write_json(root / 'hnmt/models/item/gun/arm' / ('%s_%s.json' % (gun, side)), make_gun_models.arm_model(gun, side))
    print('Wrote arm_%d' % fmt)


if __name__ == '__main__':
    for path in sys.argv[1:]:
        build(path)
