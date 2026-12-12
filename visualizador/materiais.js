import * as THREE from 'three';

// GLB files use meters with Y as the print axis.
export const layers = {
  uAmount: {value: 1},
};

// Palettes assign colors by part role. Electronics keep their source colors.
export const palettes = {
  graphite: {
    name: 'Graphite and gray (matte PETG)',
    base: '#2f353c', lid: '#707d85', hatch: '#59666d', panel: '#444c53', key: '#2fb5b0',
    roughness: 0.5, jitter: 0.05,
  },
  orange: {
    name: 'Black and orange',
    base: '#1b1d20', lid: '#272a2e', hatch: '#e8731a', panel: '#34373b', key: '#e8731a',
    roughness: 0.42, jitter: 0.03,
  },
  blue: {
    name: 'Blue and white',
    base: '#1f4e79', lid: '#e6ebef', hatch: '#2c6cab', panel: '#2b5f94', key: '#f2b705',
    roughness: 0.4, jitter: 0.04,
  },
  green: {
    name: 'Black and green',
    base: '#14181a', lid: '#2e7d4f', hatch: '#3f9b66', panel: '#1d2326', key: '#d9e021',
    roughness: 0.42, jitter: 0.04,
  },
  translucent: {
    name: 'Natural translucent PETG',
    base: '#cfe4ee', lid: '#d9eaf1', hatch: '#bcd9e6', panel: '#c4dfeb', key: '#ff8a3d',
    roughness: 0.22, jitter: 0.02, transmission: 0.6,
  },
  'by-part': {
    name: 'One color per part',
    roughness: 0.42, jitter: 0, uniqueParts: true,
  },
};

const electronics = /^(pcb_|placa$|auxiliar|porta_|ram_|chip_|ssd_|wifi|blower|radiador|condutor|rotor|eixo|processador|antena|som_|flat_botao)/;

export function partRole(name) {
  if (electronics.test(name)) return 'electronics';
  if (/^base/.test(name)) return 'base';
  if (/^tampa/.test(name)) return 'lid';
  if (/^portinhola/.test(name)) return 'hatch';
  if (/^P_/.test(name)) return 'panel';
  if (/^(chave|trava_)/.test(name)) return 'key';
  return 'other';
}

function hash(text) {
  let h = 2166136261;
  for (const c of text) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  return ((h >>> 0) % 10007) / 10007;
}

const GLSL = /* glsl */`
varying vec3 vPrintPosition;
uniform float uAmount;
const float layerHeight = 0.0002;
vec3 perturbLayer(vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection) {
  vec3 vSigmaX = normalize(dFdx(surf_pos));
  vec3 vSigmaY = normalize(dFdy(surf_pos));
  vec3 R1 = cross(vSigmaY, surf_norm);
  vec3 R2 = cross(surf_norm, vSigmaX);
  float fDet = dot(vSigmaX, R1) * faceDirection;
  vec3 vGrad = sign(fDet) * (dHdxy.x * R1 + dHdxy.y * R2);
  return normalize(abs(fDet) * surf_norm - vGrad);
}`;

function petg(color, {roughness, transmission = 0}) {
  const material = new THREE.MeshPhysicalMaterial({
    color: color, roughness: roughness, metalness: 0, clearcoat: 0.25, clearcoatRoughness: 0.45,
    ior: 1.57, specularIntensity: 0.7, transmission: transmission, thickness: 0.004,
    attenuationColor: new THREE.Color(color), attenuationDistance: 0.02,
  });
  material.onBeforeCompile = shader => {
    shader.uniforms.uAmount = layers.uAmount;
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vPrintPosition;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvPrintPosition = position;');
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <common>', `#include <common>\n${GLSL}`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        {
          float zz = vPrintPosition.y / layerHeight;
          float aa = (1.0 - smoothstep(0.3, 0.8, fwidth(zz))) * uAmount;
          float tri = abs(fract(zz) - 0.5) * 2.0;
          float ridge = tri * tri;
          vec2 dH = vec2(dFdx(ridge), dFdy(ridge)) * 0.22 * aa;
          normal = perturbLayer(-vViewPosition, normal, dH, faceDirection);
          roughnessFactor = clamp(roughnessFactor + (tri - 0.5) * 0.16 * aa, 0.05, 1.0);
          float grain = fract(sin(dot(floor(vPrintPosition / (layerHeight * 1.7)), vec3(12.9898, 78.233, 37.719))) * 43758.5453);
          diffuseColor.rgb *= 1.0 + (grain - 0.5) * 0.07 * aa + (tri - 0.5) * 0.04 * aa;
        }`);
  };
  material.customProgramCacheKey = () => 'petg-layers';
  return material;
}

function electronicMaterial(original) {
  const color = original.color ?? new THREE.Color('#888');
  const metallic = Math.abs(color.r - color.g) < 0.06 && Math.abs(color.g - color.b) < 0.07 && color.g > 0.6;
  return new THREE.MeshPhysicalMaterial({
    color: color, metalness: metallic ? 0.9 : 0.05, roughness: metallic ? 0.3 : 0.55,
    clearcoat: metallic ? 0 : 0.35, clearcoatRoughness: 0.3,
  });
}

const cache = new Map();
const electronicMaterials = new WeakMap();

export function disposeMaterials(object) {
  const original = object.userData.original ?? object.material;
  for (const material of Array.isArray(original) ? original : [original]) {
    electronicMaterials.get(material)?.dispose();
    electronicMaterials.delete(material);
    material.dispose();
  }
}

export function applyMaterials(root, paletteKey, shadows = true, electronicsOnly = false) {
  const palette = palettes[paletteKey] ?? palettes.graphite;
  for (const part of root.children) {
    const role = electronicsOnly ? 'electronics' : partRole(part.name);
    const base = new THREE.Color(palette.uniqueParts ? '#000' : palette[role] ?? '#8a949b');
    if (palette.uniqueParts) {
      base.setHSL(hash(part.name), role === 'key' ? 0.8 : 0.5, role === 'key' ? 0.5 : 0.42);
    } else if (role !== 'electronics') {
      base.offsetHSL(0, 0, (hash(part.name) - 0.5) * 2 * palette.jitter);
    }
    const key = `${paletteKey}|${role}|${base.getHexString()}`;
    part.traverse(object => {
      if (!object.isMesh) return;
      object.castShadow = shadows;
      object.receiveShadow = shadows;
      object.userData.original ??= object.material;
      if (role === 'electronics') {
        const original = object.userData.original;
        if (!electronicMaterials.has(original)) electronicMaterials.set(original, electronicMaterial(original));
        object.material = electronicMaterials.get(original);
        return;
      }
      if (!cache.has(key)) {
        cache.set(key, petg(base, {
          roughness: palette.roughness,
          transmission: role === 'key' ? 0 : palette.transmission ?? 0,
        }));
      }
      object.material = cache.get(key);
    });
  }
}
