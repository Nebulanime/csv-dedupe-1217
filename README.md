# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Nebulanime/csv-dedupe-1217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Nebulanime/csv-dedupe-1217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Judging is based on the code as text. `main.py` writes the exact Node program
below to `/output/entry.txt` (808 characters, within the 1000-character limit)
and never runs that program itself.

```js
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
// Fast CSV dedupe: native CRLF fold, one Set, first wins, order kept.
const I=process.env.MAKEFUN_INPUT_DIR||'/input',O=process.env.MAKEFUN_OUTPUT_DIR||'/output';
mkdirSync(O,{recursive:true});
for(const f of readdirSync(I)){
 if(!f.endsWith('.in'))continue;
 let t=readFileSync(I+'/'+f,'utf8');
 if(t.includes('\r'))t=t.replaceAll('\r\n','\n').replace(/\r$/,'');
 const lines=t.split('\n');
 if(lines[lines.length-1]==='')lines.pop(); // single trailing empty line ignored
 const seen=new Set(),out=lines.length?[lines[0]]:[]; // header once, unchanged
 for(let i=1;i<lines.length;i++){
  const r=lines[i];
  if(!seen.has(r)){seen.add(r);out.push(r);}
 }
 writeFileSync(O+'/'+f.slice(0,-3)+'.out',out.length?out.join('\n')+'\n':'');
}
```

## Usage

```sh
python3 main.py
```

That creates `/output/entry.txt`. The program reads `*.in` files from
`MAKEFUN_INPUT_DIR` (default `/input`), keeps each data row's first occurrence,
preserving order, normalizes CRLF to LF, and writes `*.out` files under
`MAKEFUN_OUTPUT_DIR` (default `/output`).
