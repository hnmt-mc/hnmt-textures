#version 330

#moj_import <minecraft:fog.glsl>
#moj_import <minecraft:dynamictransforms.glsl>

uniform sampler2D Sampler0;

#ifdef DISSOLVE
uniform sampler2D DissolveMaskSampler;
#endif

in float sphericalVertexDistance;
in float cylindricalVertexDistance;
#ifdef PER_FACE_LIGHTING
in vec4 vertexPerFaceColorBack;
in vec4 vertexPerFaceColorFront;
#else
in vec4 vertexColor;
#endif

#ifndef EMISSIVE
in vec4 lightMapColor;
#endif

#ifndef NO_OVERLAY
in vec4 overlayColor;
#endif

in vec2 texCoord0;
in vec3 hnmtPosition;

// hnmt: first-person gun arms. See README.md.
const vec3 HNMT_RIGHT_ARM = vec3(3.1915, 2.8302, 1.1277);
const vec3 HNMT_LEFT_ARM = vec3(2.8302, 3.1915, 0.8868);
const vec3 HNMT_SLIM_ARM = vec3(3.75, 3.0, 1.25);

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
    bool slim = hnmtNear(ratio, HNMT_SLIM_ARM[part]);
    if (!right && !slim && !hnmtNear(ratio, HNMT_LEFT_ARM[part])) return coord;

    float width = slim ? 3.0 : 4.0;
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

out vec4 fragColor;

void main() {
    vec4 color = texture(Sampler0, hnmtArmCoord(texCoord0, dFdx(hnmtPosition), dFdy(hnmtPosition), dFdx(texCoord0), dFdy(texCoord0)));
#ifdef ALPHA_CUTOUT
    if (color.a < ALPHA_CUTOUT) {
        discard;
    }
#endif

#ifdef PER_FACE_LIGHTING
    vec4 faceVertexColor = gl_FrontFacing ? vertexPerFaceColorFront : vertexPerFaceColorBack;
#else
    vec4 faceVertexColor = vertexColor;
#endif

#ifdef DISSOLVE
    if (faceVertexColor.a < texture(DissolveMaskSampler, texCoord0).a) {
        discard;
    }
    // The dissolve effect entirely replaces translucency
    faceVertexColor.a = 1.0;
#endif

    color *= faceVertexColor * ColorModulator;
#ifndef NO_OVERLAY
    color.rgb = mix(overlayColor.rgb, color.rgb, overlayColor.a);
#endif
#ifndef EMISSIVE
    color *= lightMapColor;
#endif

    fragColor = apply_fog(color, sphericalVertexDistance, cylindricalVertexDistance, FogEnvironmentalStart, FogEnvironmentalEnd, FogRenderDistanceStart, FogRenderDistanceEnd, FogColor);
}
