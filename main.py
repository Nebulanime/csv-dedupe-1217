"""Materialize the calibrated make.fun CSV dedupe entry as plain text."""

import os

MAX_CHARS = 1000
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Byte-identical to the coordinator-calibrated entry (808 chars).
ENTRY = r"""import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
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
"""


def validate(entry: str) -> None:
    """Reject an empty or oversized entry before writing anything."""
    if not entry:
        raise ValueError("entry text is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry text is {len(entry)} chars, limit is {MAX_CHARS}")


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write entry verbatim, disabling newline translation."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
