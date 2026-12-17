"""Fastest CSV dedupe sprint in Node.

This is a judged-text contest: the entry is the Node program itself,
written to /output/entry.txt. The program below is built for speed
and correctness under the exact spec:

- reads every /input/<id>.in, writes /output/<id>.out
- header printed once, unchanged, and never treated as a data row
- exact duplicate data rows removed, first occurrence kept, order kept
- rows compared as whole lines (so quoted commas need no CSV parser,
  and no parser is paid for), CRLF normalised to LF
- a single trailing empty line is ignored; every output line ends
  with a newline; an empty input yields an empty output
- one read, one split, one pass, one Set: membership and insertion
  are fused into a single Set.add plus a size check, so each row
  costs exactly one hash lookup and duplicates cost no allocation
  beyond the split the input already required
"""

import os

PROGRAM = """import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
// Header once unchanged; exact duplicate data rows (whole lines) removed,
// first occurrence and original order kept. One read, split, Set pass.
mkdirSync('/output',{recursive:true});
for(const name of readdirSync('/input').filter(n=>n.endsWith('.in')).sort()){
  const lines=readFileSync('/input/'+name,'utf8').split('\\n');
  if(lines.at(-1)==='')lines.pop(); // ignore one trailing empty line
  const seen=new Set(),out=[];
  for(let i=0;i<lines.length;i++){
    let row=lines[i];
    if(row.endsWith('\\r'))row=row.slice(0,-1); // CRLF in, LF out
    if(i===0){out.push(row);continue;} // header: once, unchanged, not deduped
    const n=seen.size;seen.add(row); // one hash lookup per row
    if(seen.size>n)out.push(row); // first occurrence only, order preserved
  }
  writeFileSync('/output/'+name.slice(0,-3)+'.out',
    out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    assert "main" not in PROGRAM or "node:fs" in PROGRAM
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(PROGRAM)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(PROGRAM)


if __name__ == "__main__":
    main()
