import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {pathToFileURL,fileURLToPath} from 'node:url';
import path from 'node:path';
import ts from 'typescript';
import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';

const root=fileURLToPath(new URL('../',import.meta.url));
const source=(await fs.readFile(path.join(root,'src/QuestionFigures.tsx'),'utf8')).replace(/^import '\.\/[^']+\.css';\r?\n/gm,'');
const code=ts.transpileModule(source,{compilerOptions:{jsx:ts.JsxEmit.ReactJSX,module:ts.ModuleKind.ESNext,target:ts.ScriptTarget.ES2022}}).outputText;
const cache=path.join(root,'node_modules/.cache/cpns-content');
await fs.mkdir(cache,{recursive:true});
const output=path.join(cache,'figures.mjs');
await fs.writeFile(output,code);
try {
  const {QuestionFigure,CellFigure}=await import(pathToFileURL(output).href);
  const bank=JSON.parse(await fs.readFile(path.join(root,'../backend/resources/content/tryouts_v2.json'),'utf8'));
  const questions=bank.filter(q=>q.figure);
  assert.equal(questions.length,15);
  for(const q of questions){
    const html=renderToStaticMarkup(React.createElement(QuestionFigure,{question:q}));
    assert.equal((html.match(/class="cat-figure-box"/g)||[]).length,q.figure.cells.length);
    if(q.figure.kind==='matrix3')assert.match(html,/repeat\(3, minmax\(0, 1fr\)\)/);
    for(const o of q.options)assert.match(renderToStaticMarkup(React.createElement(CellFigure,{cell:o.figure,label:o.text})),/<svg/);
  }
  const square=renderToStaticMarkup(React.createElement(CellFigure,{cell:{count:1,symbol:'square',rotation:90,filled:false},label:'uji orientasi'}));
  assert.match(square,/data-orientation="corner"/);
  assert.match(square,/rotate\(90\)/);
  const arrow=filled=>renderToStaticMarkup(React.createElement(CellFigure,{cell:{count:1,symbol:'arrow',rotation:0,filled},label:'uji isian'}));
  assert.notEqual(arrow(true),arrow(false));
  assert.match(arrow(true),/fill="currentColor"/);
  assert.match(arrow(false),/fill="none"/);
  console.log('PASS: 15 figural questions and 75 options render; 3x3 grid, visible orientation and fill are encoded. No browser/pixel claim.');
}finally{await fs.rm(output);}
