#!/usr/bin/env python3
"""HWPX 본문을 구조와 함께 읽는다.

기본 출력은 문단마다 한 줄이며, 표 안 문단은 [표 r,c] 주소와 함께 들여 쓴다.
--map 을 주면 sec 직계 자식의 인덱스 지도(hwpx-master 2단계)를 출력한다.

사용: python3 hwpx_text.py 입력.hwpx [--map]
필요: pip install lxml
"""
import sys
import zipfile

from lxml import etree


def ln(e):
    return etree.QName(e).localname


def p_text(p):
    """p 자신의 run에 있는 글만(하위 표 제외)."""
    out = []
    for r in p:
        if ln(r) != 'run':
            continue
        for c in r:
            if ln(c) == 't' and c.text:
                out.append(c.text)
    return ''.join(out)


def walk(node, depth, lines):
    for child in node:
        name = ln(child)
        if name == 'p':
            txt = p_text(child)
            if txt.strip():
                lines.append('  ' * depth + txt)
            for r in child:
                if ln(r) != 'run':
                    continue
                for c in r:
                    if ln(c) == 'tbl':
                        walk_table(c, depth + 1, lines)
        elif name not in ('linesegarray',):
            walk(child, depth, lines)


def walk_table(tbl, depth, lines):
    lines.append('  ' * (depth - 1) + f"[표 {tbl.get('rowCnt')}×{tbl.get('colCnt')}]")
    for tc in tbl.iter():
        if ln(tc) != 'tc' or tc.getparent().getparent() is not tbl:
            continue
        addr = next((c for c in tc if ln(c) == 'cellAddr'), None)
        sub = next((c for c in tc if ln(c) == 'subList'), None)
        if sub is None:
            continue
        cell = []
        walk(sub, 0, cell)
        if cell:
            tag = f"[{addr.get('rowAddr')},{addr.get('colAddr')}] " if addr is not None else ''
            lines.append('  ' * depth + tag + ' / '.join(s.strip() for s in cell))


def sections(z):
    names = [n for n in z.namelist() if n.startswith('Contents/section') and n.endswith('.xml')]
    return sorted(names, key=lambda n: int(''.join(ch for ch in n if ch.isdigit()) or 0))


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    z = zipfile.ZipFile(sys.argv[1])
    for name in sections(z):
        root = etree.fromstring(z.read(name))
        print(f'===== {name}')
        if '--map' in sys.argv:
            for i, child in enumerate(root):
                if ln(child) == 'p':
                    texts = [t.text for t in child.iter() if ln(t) == 't' and t.text and t.text.strip()]
                    has_tbl = any(ln(t) == 'tbl' for t in child.iter())
                    print(f"[{i}] p{' (표 포함)' if has_tbl else ''}: {'|'.join(texts)[:80]}")
                else:
                    print(f'[{i}] {ln(child)}')
        else:
            lines = []
            walk(root, 0, lines)
            print('\n'.join(lines))


if __name__ == '__main__':
    main()
