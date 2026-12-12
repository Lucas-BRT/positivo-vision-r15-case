import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {TransformControls} from 'three/addons/controls/TransformControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';

const visor = document.querySelector('#visor');
const status = document.querySelector('#status');
const modelo = document.querySelector('#modelo');
const projeto = document.querySelector('#projeto');
const lista = document.querySelector('#peca');
const mover = document.querySelector('#mover');
const girar = document.querySelector('#girar');
const params = new URLSearchParams(location.search);
if (params.get('vista') === 'explodida') {
  modelo.value = 'manutencao';
}
const inicial = params.get('projeto') ?? 'r15-case';
if ([...projeto.options].some(option => option.value === inicial)) projeto.value = inicial;
const url = name => `/modelos/${projeto.value}/${name}.glb`;
// A placa tem um único modelo, sem vista explodida.
const ajustarVista = () => { modelo.disabled = projeto.value === 'placa'; };
ajustarVista();

function iniciar() {
  const renderer = new THREE.WebGLRenderer({antialias: true, powerPreference: 'low-power'});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
  visor.append(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#25303d');
  scene.add(new THREE.HemisphereLight(0xe4efff, 0xb2a49a, 2));
  const light = new THREE.DirectionalLight(0xffffff, 2);
  light.position.set(2, 5, 4);
  scene.add(light);

  const camera = new THREE.PerspectiveCamera(40, 1, 0.001, 100);
  const orbit = new OrbitControls(camera, renderer.domElement);
  const transform = new TransformControls(camera, renderer.domElement);
  scene.add(transform.getHelper());
  transform.setSize(0.85);
  const loader = new GLTFLoader();
  const ray = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  const annotatedNames = {
    P_energia: 'Lateral de energia', P_hdmi: 'Lateral HDMI', auxiliar: 'Placa auxiliar',
    ssd_instalado: 'SSD', blower: 'Carcaça do ventilador', condutor: 'Tubo de calor',
    base: 'Base', tampa: 'Tampa', portinhola: 'Portinhola', placa: 'Placa-mãe',
  };
  const label = name => annotatedNames[name] ?? name.replaceAll('_', ' ');
  let root, version, sequence = 0, start, framePending = false, updating = false;
  let initials = new Map();

  function draw() {
    if (framePending) return;
    framePending = true;
    requestAnimationFrame(() => {
      framePending = false;
      renderer.render(scene, camera);
    });
  }

  function frame() {
    if (!root) return;
    const sphere = new THREE.Box3().setFromObject(root).getBoundingSphere(new THREE.Sphere());
    const vertical = THREE.MathUtils.degToRad(camera.fov / 2);
    const angle = Math.min(vertical, Math.atan(Math.tan(vertical) * camera.aspect));
    const distance = sphere.radius / Math.sin(angle) * 1.15;
    const direction = new THREE.Vector3(1, 0.9, 1).normalize();
    orbit.target.copy(sphere.center);
    camera.position.copy(sphere.center).addScaledVector(direction, distance);
    orbit.update();
    draw();
  }

  function select(object) {
    if (object) {
      transform.attach(object);
      lista.value = object.uuid;
      status.textContent = label(object.name);
    } else {
      transform.detach();
      lista.value = '';
      status.textContent = 'Prévia atualizada automaticamente';
    }
    draw();
  }

  function dispose(tree) {
    tree.traverse(object => {
      object.geometry?.dispose();
      const materials = Array.isArray(object.material) ? object.material : [object.material];
      for (const material of materials) material?.dispose();
    });
  }

  async function load(name, reframe = true) {
    const ticket = ++sequence;
    const response = await fetch(url(name), {cache: 'no-store'});
    if (!response.ok) throw new Error('Arquivo GLB indisponível.');
    const incoming = (await loader.parseAsync(await response.arrayBuffer(), '')).scene;
    if (ticket !== sequence) {
      dispose(incoming);
      return;
    }
    select(null);
    if (root) {
      scene.remove(root);
      dispose(root);
    }
    root = incoming;
    scene.add(root);
    for (const object of [...root.children]) {
      const pivot = new THREE.Group();
      pivot.name = object.name;
      const center = new THREE.Box3().setFromObject(object).getCenter(new THREE.Vector3());
      pivot.position.copy(root.worldToLocal(center));
      root.add(pivot);
      pivot.attach(object);
    }
    version = response.headers.get('ETag');
    initials = new Map(root.children.map(object => [
      object,
      {position: object.position.clone(), quaternion: object.quaternion.clone()},
    ]));
    const options = [...initials.keys()].map(object => new Option(label(object.name), object.uuid));
    lista.replaceChildren(new Option('Selecione', ''), ...options);
    lista.disabled = options.length === 0;
    if (reframe) frame();
    draw();
  }

  const showError = error => { status.textContent = error.message; };
  modelo.addEventListener('change', () => load(modelo.value).catch(showError));
  projeto.addEventListener('change', () => {
    ajustarVista();
    const endereco = new URL(location);
    endereco.searchParams.set('projeto', projeto.value);
    history.replaceState(null, '', endereco);
    load(modelo.value).catch(showError);
  });
  lista.addEventListener('change', () => select(root?.getObjectByProperty('uuid', lista.value)));
  mover.addEventListener('click', () => setMode('translate'));
  girar.addEventListener('click', () => setMode('rotate'));
  document.querySelector('#enquadrar').addEventListener('click', frame);
  document.querySelector('#repor-pecas').addEventListener('click', () => {
    for (const [object, initial] of initials) {
      object.position.copy(initial.position);
      object.quaternion.copy(initial.quaternion);
    }
    draw();
  });

  function setMode(mode) {
    transform.setMode(mode);
    mover.setAttribute('aria-pressed', mode === 'translate');
    girar.setAttribute('aria-pressed', mode === 'rotate');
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
    camera.aspect = visor.clientWidth / Math.max(1, visor.clientHeight);
    camera.updateProjectionMatrix();
    renderer.setSize(visor.clientWidth, visor.clientHeight, false);
    draw();
  }).observe(visor);

  setInterval(async () => {
    if (!version || updating || transform.dragging || document.hidden) return;
    updating = true;
    const name = modelo.value;
    const ticket = sequence;
    try {
      const response = await fetch(url(name), {method: 'HEAD', cache: 'no-store'});
      if (response.ok && ticket === sequence && response.headers.get('ETag') !== version) {
        await load(name, false);
      }
    } catch (error) {
      showError(error);
    } finally {
      updating = false;
    }
  }, 1000);
  load(modelo.value).catch(showError);
}

try {
  iniciar();
} catch (error) {
  status.textContent = `Não foi possível iniciar o visualizador: ${error.message}`;
}
