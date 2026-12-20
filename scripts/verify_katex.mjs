import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import katex from 'katex';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const unitsDir = path.resolve(__dirname, '../src/data/units');
const jsonFiles = fs.readdirSync(unitsDir).filter((f) => f.endsWith('.json'));

let checkedExpressions = 0;
const errors = [];

function checkText(text, context) {
  if (!text) return;
  // Extract display math $$...$$ first
  let rest = text.replace(/\$\$([\s\S]*?)\$\$/g, (_, expr) => {
    checkedExpressions++;
    try {
      katex.renderToString(expr.trim(), { displayMode: true, throwOnError: true, strict: false });
    } catch (err) {
      errors.push({ context, mode: 'display', expr: expr.trim(), message: err.message });
    }
    return ' ';
  });
  // Extract inline math $...$ (ignoring escaped \$)
  rest = rest.replace(/\\\$/g, 'ESCAPED_DOLLAR');
  rest.replace(/\$([^$]+)\$/g, (_, expr) => {
    checkedExpressions++;
    try {
      katex.renderToString(expr.trim(), { displayMode: false, throwOnError: true, strict: false });
    } catch (err) {
      errors.push({ context, mode: 'inline', expr: expr.trim(), message: err.message });
    }
    return ' ';
  });
}

for (const file of jsonFiles) {
  const data = JSON.parse(fs.readFileSync(path.join(unitsDir, file), 'utf-8'));
  for (const n of data.notationNotes || []) checkText(n, `${file}:notation`);
  for (const p of data.patterns || []) {
    checkText(p.title, `${file}:${p.id}:title`);
    checkText(p.spotItFast, `${file}:${p.id}:spotItFast`);
    checkText(p.primaryTraps, `${file}:${p.id}:primaryTraps`);
    checkText(p.notesShortcut, `${file}:${p.id}:notesShortcut`);
  }
  for (const q of data.problems || []) {
    checkText(q.statement, `${file}:${q.id}:statement`);
    for (const o of q.options || []) {
      checkText(o.text, `${file}:${q.id}:option-${o.key}`);
    }
    checkText(q.solution, `${file}:${q.id}:solution`);
    checkText(q.fastSolution, `${file}:${q.id}:fastSolution`);
    checkText(q.standardSolution, `${file}:${q.id}:standardSolution`);
    for (const alt of q.alternativeApproaches || []) {
      checkText(alt, `${file}:${q.id}:altApproach`);
    }
    checkText(q.commonMistake, `${file}:${q.id}:commonMistake`);
  }
}

console.log(`Checked ${checkedExpressions} KaTeX expressions across ${jsonFiles.length} unit JSON file(s).`);
if (errors.length > 0) {
  console.error(`FOUND ${errors.length} KaTeX ERROR(S):`);
  for (const e of errors) {
    console.error(` - [${e.context}] (${e.mode}) ${e.message}\n   expr: ${e.expr}`);
  }
  process.exit(1);
}
console.log('ALL KATEX EXPRESSIONS RENDERED CLEANLY WITH 0 ERRORS!');
