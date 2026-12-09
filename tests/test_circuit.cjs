const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const normalizeStart = html.indexOf('function normalize(node, negate) {');
const buildersStart = html.indexOf('function buildSwitchBlock', normalizeStart);
const buildersEnd = html.indexOf('//  Full circuit with battery + lamp', buildersStart);
assert.ok(normalizeStart >= 0 && buildersStart > normalizeStart && buildersEnd > buildersStart,
  'Could not locate circuit renderer functions in index.html');

const sandbox = { t: (key) => key };
vm.createContext(sandbox);
vm.runInContext(
  html.slice(normalizeStart, buildersEnd),
  sandbox,
  { filename: 'index.html#circuit-functions' }
);

function variable(name) { return { type: 'variable', name }; }
function not(child) { return { type: 'not', child }; }
function binary(op, left, right) { return { type: 'binary', op, left, right }; }

function evaluate(node, state) {
  if (node.type === 'variable') return !!state[node.name];
  if (node.type === 'not') return !evaluate(node.child, state);
  const left = evaluate(node.left, state);
  const right = evaluate(node.right, state);
  switch (node.op) {
    case '^': return left && right;
    case 'v': return left || right;
    case '>': return !left || right;
    case '<': return left === right;
    case '@': return left !== right;
    case '|': return !(left && right);
    case '#': return !(left || right);
    default: throw new Error('Unsupported operator: ' + node.op);
  }
}

const A = variable('A');
const B = variable('B');
const C = variable('C');
const expressions = [
  ...['^', 'v', '>', '<', '@', '|', '#'].map(op => binary(op, A, B)),
  not(A), not(binary('^', A, B)), not(binary('v', A, B)),
  not(binary('>', A, B)), not(binary('<', A, B)),
  not(binary('@', A, B)), not(binary('|', A, B)), not(binary('#', A, B)),
  binary('^', binary('v', A, not(B)), binary('#', B, C)),
  not(binary('v', binary('^', A, B), binary('>', C, A))),
  binary('@', binary('|', A, B), binary('<', B, C)),
];

let checks = 0;
for (const ast of expressions) {
  for (const a of [false, true]) {
    for (const b of [false, true]) {
      for (const c of [false, true]) {
        const state = { A: a, B: b, C: c };
        const nnf = sandbox.normalize(ast, false);
        const circuit = sandbox.buildCircuitSVG(nnf, state);
        const expected = evaluate(ast, state);
        assert.notEqual(circuit.width, 0, 'Circuit renderer returned an empty circuit');
        assert.equal(circuit.conducts, expected,
          'Circuit mismatch for input state ' + JSON.stringify(state));
        checks += 1;
      }
    }
  }
}
console.log(`Circuit renderer: ${checks} expression/state combinations passed.`);
