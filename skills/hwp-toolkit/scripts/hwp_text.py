#!/usr/bin/env python3
"""HWP(바이너리) 본문 글자를 표 안 글자까지 모두 뽑는다.

hwp5txt는 표 안의 글을 놓치는 경우가 많다. 이 스크립트는 BodyText/Section* 스트림을
직접 풀어 문단 텍스트 레코드(태그 67)를 읽으므로 표·글상자 안의 글도 나온다.
표가 시작되는 곳에는 [표] 표시를 넣고, 중첩 깊이만큼 들여 쓴다.

사용: python3 hwp_text.py 입력.hwp [--preview]
  --preview  미리보기 텍스트(PrvText)만 빠르게 출력
필요: pip install olefile
"""
import struct
import sys
import zlib

import olefile

TAG_PARA_TEXT, TAG_TABLE = 67, 77
# 확장 컨트롤 문자(뒤에 12바이트가 더 붙어 총 16바이트를 차지함)
EXTENDED = {1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23}


def para_text(rec: bytes) -> str:
    out, j = [], 0
    while j + 1 < len(rec):
        c = struct.unpack_from('<H', rec, j)[0]
        if c >= 32:
            out.append(chr(c))
            j += 2
        elif c in EXTENDED:
            if c == 9:
                out.append('\t')
            j += 16
        else:
            if c == 10:
                out.append('\n')
            j += 2
    return ''.join(out)


def section_streams(ole):
    names = [s for s in ole.listdir() if s[0] == 'BodyText' and s[1].startswith('Section')]
    return sorted(names, key=lambda s: int(s[1][7:]))


def extract(path: str) -> str:
    ole = olefile.OleFileIO(path)
    header = ole.openstream('FileHeader').read()
    compressed = bool(header[36] & 1)
    if header[36] & 2:
        raise SystemExit('암호가 걸린 문서는 읽을 수 없습니다.')
    lines = []
    for s in section_streams(ole):
        data = ole.openstream(s).read()
        if compressed:
            data = zlib.decompress(data, -15)
        i = 0
        while i + 4 <= len(data):
            h = struct.unpack_from('<I', data, i)[0]
            i += 4
            tag, level, size = h & 0x3FF, (h >> 10) & 0x3FF, (h >> 20) & 0xFFF
            if size == 0xFFF:
                size = struct.unpack_from('<I', data, i)[0]
                i += 4
            rec = data[i:i + size]
            i += size
            if tag == TAG_PARA_TEXT:
                txt = para_text(rec).rstrip()
                if txt:
                    lines.append('  ' * max(level - 1, 0) + txt)
            elif tag == TAG_TABLE:
                lines.append('  ' * max(level - 1, 0) + '[표]')
    return '\n'.join(lines)


def preview(path: str) -> str:
    ole = olefile.OleFileIO(path)
    return ole.openstream('PrvText').read().decode('utf-16le', errors='replace')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = sys.argv[1]
    print(preview(src) if '--preview' in sys.argv else extract(src))
