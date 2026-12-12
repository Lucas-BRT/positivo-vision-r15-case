import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {TransformControls} from 'three/addons/controls/TransformControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {applyMaterials, layers, disposeMaterials, palettes} from './materiais.js';

const $ = selector => document.querySelector(selector);
const viewer = $('#viewer');
const status = $('#status');
const project = $('#project');
const partList = $('#part');
const move = $('#move');
const rotate = $('#rotate');
const explosion = $('#explosion');
const explosionValue = $('#explosion-value');
const animate = $('#animate');
const color = $('#color');
const layerToggle = $('#layers');
const shadowToggle = $('#shadows');
const params = new URLSearchParams(location.search);

for (const [key, palette] of Object.entries(palettes)) color.append(new Option(palette.name, key));
const legacyColors = new Map([
  ['grafite', 'graphite'], ['laranja', 'orange'], ['azul', 'blue'], ['verde', 'green'],
  ['translucido', 'translucent'], ['porpeca', 'by-part'],
]);
const colorParam = params.get('color') ?? legacyColors.get(params.get('cor'));
color.value = Object.hasOwn(palettes, colorParam) ? colorParam : 'graphite';
const startsExploded = params.get('view') === 'exploded' || params.get('vista') === 'explodida';
explosion.value = params.get('explosion') ?? params.get('explosao') ?? (startsExploded ? '100' : '0');
const initialProject = params.get('project') ?? params.get('projeto') ?? 'r15-case';
if ([...project.options].some(option => option.value === initialProject)) project.value = initialProject;
const url = name => `/modelos/${project.value}/${name}.glb`;
// The standalone motherboard has a single view.
const updateViewControls = () => {
  const boardOnly = project.value === 'placa';
  explosion.disabled = boardOnly;
  animate.disabled = boardOnly;
};
updateViewControls();

function startViewer() {
  const renderer = new THREE.WebGLRenderer({antialias: true, powerPreference: 'low-power'});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  viewer.append(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#25303d');
  const pmrem = new THREE.PMREMGenerator(renderer);
  const studio = new RoomEnvironment();
  scene.environment = pmrem.fromScene(studio, 0.04).texture;
  studio.dispose();
  pmrem.dispose();
  scene.environmentIntensity = 0.75;
  scene.add(new THREE.HemisphereLight(0xe4efff, 0x8a7d74, 0.6));
  const light = new THREE.DirectionalLight(0xfff4e5, 2.4);
  light.castShadow = true;
  light.shadow.mapSize.set(2048, 2048);
  light.shadow.bias = -0.0004;
  light.shadow.normalBias = 0.002;
  scene.add(light, light.target);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShadowMaterial({opacity: 0.35}));
  ground.rotation.x = -Math.PI / 2;
  ground.receiveShadow = true;
  scene.add(ground);

  const camera = new THREE.PerspectiveCamera(40, 1, 0.001, 100);
  const orbit = new OrbitControls(camera, renderer.domElement);
  const transform = new TransformControls(camera, renderer.domElement);
  scene.add(transform.getHelper());
  transform.setSize(0.85);
  const loader = new GLTFLoader();
  const ray = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  const annotatedNames = {
    P_energia: 'Power input panel', P_hdmi: 'HDMI panel', P_lateral_portas: 'Port panel',
    P_lateral_exaustao: 'Exhaust panel', auxiliar: 'Auxiliary board', pcb_placa: 'Motherboard PCB',
    ssd_instalado: 'SSD', blower: 'Blower housing', condutor: 'Heat pipe',
    base: 'Base', tampa: 'Lid', portinhola: 'Access hatch', placa: 'Motherboard',
    placa_botao_db: 'Power button board', flat_power_fpc: 'Power button ribbon',
    flat_botao: 'Power button ribbon', fpc_botao_energia: 'Power button ribbon connector',
    fpc_teclado: 'Keyboard ribbon connector', dissipador_placa: 'Heat spreader',
    dissipador_tubo_ate_cooler: 'Heat pipe to blower', dissipador_tubo_lateral: 'Side heat pipe',
    dissipador_tubo_topo: 'Top heat pipe', blower_aletas: 'Blower fins',
    blower_carcaca: 'Blower housing', m2_2280_soquete: 'M.2 2280 socket',
    conector_ventilador: 'Fan connector', conector_bateria: 'Battery connector',
    ram_inferior: 'Lower RAM', ram_superior: 'Upper RAM', ram_soquetes: 'RAM sockets',
    bateria: 'Battery', radiador: 'Heatsink', processador: 'Processor', eixo: 'Shaft',
  };
  const partWords = {
    amostra: 'sample', antena: 'antenna', apoio: 'standoff', chave: 'key',
    direita: 'right', esquerda: 'left', frente: 'front', tras: 'rear',
    tampa: 'lid', porta: 'port', som: 'speaker', indutor: 'inductor',
    parafuso: 'screw', dissipador: 'heatsink', trava: 'lock', portinhola: 'hatch', m2: 'M.2', ram: 'RAM',
    usb: 'USB', hdmi: 'HDMI', fpc: 'FPC', wifi: 'Wi-Fi',
  };
  const label = name => {
    const meshName = name.replace(/^pcb_/, '');
    const text = annotatedNames[name] ?? annotatedNames[meshName] ??
      meshName.split('_').map(word => partWords[word] ?? word).join(' ');
    return text.charAt(0).toUpperCase() + text.slice(1);
  };
  let root, versions = '', sequence = 0, start, framePending = false, updating = false;
  let parts = [];
  let animationFrame = null;

  function draw() {
    if (framePending) return;
    framePending = true;
    requestAnimationFrame(() => {
      framePending = false;
      renderer.render(scene, camera);
    });
  }

  // Interpolate from the assembled position to the exploded position.
  function applyExplosion(t = Number(explosion.value) / 100, resetRotation = false) {
    if (project.value === 'placa') t = 0;
    for (const part of parts) {
      part.object.position.copy(part.base).addScaledVector(part.delta, t);
      if (resetRotation) part.object.quaternion.identity();
    }
    const percentage = `${Math.round(t * 100)}%`;
    explosionValue.value = percentage;
    explosion.setAttribute('aria-valuetext', percentage);
    draw();
  }

  function frame(bounds) {
    if (!root) return;
    root.updateMatrixWorld(true);
    const sphere = (bounds ?? new THREE.Box3().setFromObject(root)).getBoundingSphere(new THREE.Sphere());
    const vertical = THREE.MathUtils.degToRad(camera.fov / 2);
    const angle = Math.min(vertical, Math.atan(Math.tan(vertical) * camera.aspect));
    const distance = sphere.radius / Math.sin(angle) * 1.15;
    const direction = new THREE.Vector3(1, 0.9, 1).normalize();
    orbit.target.copy(sphere.center);
    camera.position.copy(sphere.center).addScaledVector(direction, distance);
    orbit.update();
    draw();
  }

  function fitLighting(bounds) {
    const size = bounds.getSize(new THREE.Vector3());
    const radius = size.length() / 2;
    const center = bounds.getCenter(new THREE.Vector3());
    light.position.copy(center).add(new THREE.Vector3(0.45, 1, 0.55).normalize().multiplyScalar(radius * 3));
    light.target.position.copy(center);
    const s = light.shadow.camera;
    s.left = s.bottom = -radius * 1.3;
    s.right = s.top = radius * 1.3;
    s.near = radius * 0.5;
    s.far = radius * 7;
    s.updateProjectionMatrix();
    ground.scale.setScalar(radius * 6);
    ground.position.copy(center);
    ground.position.y = bounds.min.y - radius * 0.002;
  }

  function select(object) {
    if (object) {
      transform.attach(object);
      partList.value = object.uuid;
      status.textContent = label(object.name);
    } else {
      transform.detach();
      partList.value = '';
      status.textContent = 'Preview updates when CAD assets are rebuilt';
    }
    draw();
  }

  function dispose(tree) {
    tree.traverse(object => {
      object.geometry?.dispose();
      if (object.isMesh) disposeMaterials(object);
    });
  }

  async function fetchModel(address) {
    const response = await fetch(address, {cache: 'no-store'});
    if (!response.ok) throw new Error('The GLB model could not be loaded.');
    const scene = (await loader.parseAsync(await response.arrayBuffer(), '')).scene;
    return {scene, etag: response.headers.get('ETag') ?? ''};
  }

  const getCenter = object => new THREE.Box3().setFromObject(object).getCenter(new THREE.Vector3());

  async function load(reframe = true) {
    const ticket = ++sequence;
    const boardOnly = project.value === 'placa';
    const assembledAddress = url('montada');
    const explodedAddress = url('manutencao');
    const assembled = await fetchModel(assembledAddress);
    let exploded;
    try {
      if (!boardOnly) exploded = await fetchModel(explodedAddress);
    } catch (error) {
      dispose(assembled.scene);
      if (ticket === sequence) throw error;
      return;
    }
    if (ticket !== sequence) {
      dispose(assembled.scene);
      if (exploded) dispose(exploded.scene);
      return;
    }
    select(null);
    if (root) {
      scene.remove(root);
      dispose(root);
    }
    root = assembled.scene;
    scene.add(root);
    root.updateMatrixWorld(true);

    // Match parts by their exported mesh names.
    const targets = new Map();
    if (exploded) {
      exploded.scene.updateMatrixWorld(true);
      for (const object of exploded.scene.children) targets.set(object.name, {object, center: getCenter(object)});
    }
    parts = [];
    const addPivot = (object, delta) => {
      const pivot = new THREE.Group();
      pivot.name = object.name;
      pivot.position.copy(root.worldToLocal(getCenter(object)));
      root.add(pivot);
      pivot.attach(object);
      return {object: pivot, base: pivot.position.clone(), delta};
    };
    for (const object of [...root.children]) {
      const target = targets.get(object.name);
      const delta = target ? root.worldToLocal(target.center.clone()).sub(root.worldToLocal(getCenter(object))) : new THREE.Vector3();
      targets.delete(object.name);
      parts.push(addPivot(object, delta));
    }
    // The electronics are included only in the exploded file and stay at their assembled positions.
    for (const {object} of targets.values()) {
      root.attach(object);
      parts.push(addPivot(object, new THREE.Vector3()));
    }
    if (exploded) dispose(exploded.scene);
    versions = assembled.etag + (exploded?.etag ?? '');
    const options = parts.map(({object}) => new Option(label(object.name), object.uuid));
    partList.replaceChildren(new Option('Select a part', ''), ...options);
    partList.disabled = options.length === 0;
    applyMaterials(root, color.value, shadowToggle.checked, boardOnly);
    layers.uAmount.value = layerToggle.checked ? 1 : 0;
    const bounds = new THREE.Box3().setFromObject(root);
    applyExplosion(1);
    bounds.expandByObject(root);
    fitLighting(bounds);
    applyExplosion();
    if (reframe) frame(bounds);
    draw();
  }

  const showError = error => { status.textContent = error.message; };
  project.addEventListener('change', () => {
    stopAnimation();
    updateViewControls();
    const address = new URL(location);
    address.searchParams.set('project', project.value);
    history.replaceState(null, '', address);
    load().catch(showError);
  });
  explosion.addEventListener('input', () => {
    stopAnimation();
    applyExplosion();
  });
  color.addEventListener('change', () => {
    if (root) applyMaterials(root, color.value, shadowToggle.checked, project.value === 'placa');
    const address = new URL(location);
    address.searchParams.set('color', color.value);
    history.replaceState(null, '', address);
    draw();
  });
  layerToggle.addEventListener('change', () => { layers.uAmount.value = layerToggle.checked ? 1 : 0; draw(); });
  shadowToggle.addEventListener('change', () => {
    ground.visible = shadowToggle.checked;
    renderer.shadowMap.enabled = shadowToggle.checked;
    if (root) applyMaterials(root, color.value, shadowToggle.checked, project.value === 'placa');
    scene.traverse(o => { if (o.material) o.material.needsUpdate = true; });
    draw();
  });
  partList.addEventListener('change', () => select(root?.getObjectByProperty('uuid', partList.value)));
  move.addEventListener('click', () => setMode('translate'));
  rotate.addEventListener('click', () => setMode('rotate'));
  $('#frame').addEventListener('click', () => frame());
  $('#reset-parts').addEventListener('click', () => applyExplosion(Number(explosion.value) / 100, true));

  function stopAnimation() {
    if (animationFrame === null) return;
    cancelAnimationFrame(animationFrame);
    animationFrame = null;
    animate.setAttribute('aria-pressed', 'false');
  }

  animate.addEventListener('click', () => {
    if (animationFrame !== null) {
      stopAnimation();
      return;
    }
    animate.setAttribute('aria-pressed', 'true');
    const started = performance.now();
    const initialAmount = Number(explosion.value) / 100;
    const initialPhase = Math.acos(1 - 2 * initialAmount);
    const step = now => {
      const phase = initialPhase + (now - started) / 5000 * 2 * Math.PI;
      const t = 0.5 - 0.5 * Math.cos(phase);
      explosion.value = Math.round(t * 100);
      applyExplosion(t);
      animationFrame = requestAnimationFrame(step);
    };
    animationFrame = requestAnimationFrame(step);
  });

  function setMode(mode) {
    transform.setMode(mode);
    move.setAttribute('aria-pressed', mode === 'translate');
    rotate.setAttribute('aria-pressed', mode === 'rotate');
    draw();
  }

  const canvas = renderer.domElement;
  canvas.addEventListener('pointerdown', event => {
    start = {x: event.clientX, y: event.clientY, onGizmo: transform.dragging};
  });
  canvas.addEventListener('pointerup', event => {
    if (!start || !root || event.button !== 0 || start.onGizmo ||
        Math.hypot(event.clientX - start.x, event.clientY - start.y) > 4) return;
    const rect = canvas.getBoundingClientRect();
    pointer.set((event.clientX - rect.left) / rect.width * 2 - 1,
                1 - (event.clientY - rect.top) / rect.height * 2);
    ray.setFromCamera(pointer, camera);
    let object = ray.intersectObject(root, true)[0]?.object;
    while (object && object.parent !== root) object = object.parent;
    select(object);
  });

  transform.addEventListener('dragging-changed', ({value}) => { orbit.enabled = !value; });
  transform.addEventListener('change', draw);
  orbit.addEventListener('change', draw);
  new ResizeObserver(() => {
    camera.aspect = viewer.clientWidth / Math.max(1, viewer.clientHeight);
    camera.updateProjectionMatrix();
    renderer.setSize(viewer.clientWidth, viewer.clientHeight, false);
    draw();
  }).observe(viewer);

  setInterval(async () => {
    if (!versions || updating || transform.dragging || document.hidden) return;
    updating = true;
    const ticket = sequence;
    try {
      const names = project.value === 'placa' ? ['montada'] : ['montada', 'manutencao'];
      const etags = await Promise.all(names.map(async name => {
        const response = await fetch(url(name), {method: 'HEAD', cache: 'no-store'});
        return response.ok ? response.headers.get('ETag') ?? '' : null;
      }));
      if (!etags.includes(null) && ticket === sequence && etags.join('') !== versions) await load(false);
    } catch (error) {
      showError(error);
    } finally {
      updating = false;
    }
  }, 1000);
  load().catch(showError);
}

try {
  startViewer();
} catch (error) {
  status.textContent = `Could not start the viewer: ${error.message}`;
}
