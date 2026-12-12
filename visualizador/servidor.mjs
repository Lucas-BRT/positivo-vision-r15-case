import {createReadStream} from 'node:fs';
import {stat} from 'node:fs/promises';
import {createServer} from 'node:http';
import {resolve, sep} from 'node:path';
import {fileURLToPath} from 'node:url';

const directory = fileURLToPath(new URL('.', import.meta.url));
// Variante a visualizar: node visualizador/servidor.mjs [r15-case|r15-case-slim|placa]
// Os três projetos ficam em /modelos/<projeto>/<vista>.glb. A variante só define o inicial.
const variant = process.argv[2] || process.env.VARIANTE || 'r15-case';
const projects = ['r15-case', 'r15-case-slim', 'placa', 'r15-case-slim-v3/a-padrao',
  'r15-case-reta/a-padrao', 'r15-case-reta/b-baixa', 'r15-case-reta/c-ventilada',
  'r15-case-slim-v3/b-baixa', 'r15-case-slim-v3/c-ventilada'];
const routes = new Map([
  ['/', ['index.html', 'text/html; charset=utf-8']],
  ['/estilo.css', ['estilo.css', 'text/css']],
  ['/visualizador.js', ['visualizador.js', 'text/javascript']],
  ['/modelos/montada.glb', ['../' + variant + '/modelos/' + (variant === 'placa' ? 'placa' : 'montada') + '.glb', 'model/gltf-binary']],
  ['/modelos/manutencao.glb', ['../' + variant + '/modelos/' + (variant === 'placa' ? 'placa' : 'manutencao') + '.glb', 'model/gltf-binary']],
]);
const library = resolve(directory, 'node_modules/three');

const server = createServer(async (request, response) => {
  const {pathname} = new URL(request.url, 'http://127.0.0.1');
  if (!['GET', 'HEAD'].includes(request.method)) {
    response.writeHead(405, {Allow: 'GET, HEAD'}).end();
    return;
  }
  const {search} = new URL(request.url, 'http://127.0.0.1');
  if (pathname === '/' && !search && process.argv[2]) {
    response.writeHead(302, {Location: `/?projeto=${variant}`}).end();
    return;
  }
  let route = routes.get(pathname);
  // /modelos/<projeto>/<vista>.glb serve qualquer projeto. A placa tem um único modelo.
  const model = pathname.match(/^\/modelos\/([\w/-]+)\/(montada|manutencao)\.glb$/);
  if (model && projects.includes(model[1])) {
    const name = model[1] === 'placa' ? 'placa' : model[2];
    route = ['../' + model[1] + '/modelos/' + name + '.glb', 'model/gltf-binary'];
  }
  let file, contentType;
  if (route) {
    file = resolve(directory, route[0]);
    contentType = route[1];
  } else if (pathname.startsWith('/three/') && pathname.endsWith('.js')) {
    file = resolve(library, pathname.slice('/three/'.length));
    if (!file.startsWith(library + sep)) {
      response.writeHead(404).end();
      return;
    }
    contentType = 'text/javascript';
  } else {
    response.writeHead(404).end();
    return;
  }
  try {
    const info = await stat(file);
    if (!info.isFile()) {
      response.writeHead(404).end();
      return;
    }
    response.writeHead(200, {
      'Content-Type': contentType,
      'Content-Length': info.size,
      'Cache-Control': 'no-cache',
      ETag: `"${info.size}-${info.mtimeMs}"`,
    });
    if (request.method === 'HEAD') {
      response.end();
    } else {
      const stream = createReadStream(file);
      stream.on('error', () => response.destroy());
      response.on('close', () => stream.destroy());
      stream.pipe(response);
    }
  } catch {
    response.writeHead(404).end();
  }
});

server.listen(Number(process.env.PORT || 38767), '127.0.0.1', () => {
  console.log(`Prévia do Vision R15 () em http://127.0.0.1:${server.address().port}/`);
});
