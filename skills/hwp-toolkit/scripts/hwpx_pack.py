#!/usr/bin/env python3
"""풀어 둔 HWPX 폴더를 다시 .hwpx로 묶는다.

한글이 파일을 여는 조건:
  1) mimetype 이 zip의 첫 항목이고 압축하지 않은(STORED) 상태
  2) 나머지는 원본 zip과 같은 순서
원본 .hwpx를 --like 로 주면 그 파일의 항목 순서를 그대로 따른다.
묶은 뒤 testzip과 모든 XML 파싱을 검사한다.

사용: python3 hwpx_pack.py 풀어둔폴더 출력.hwpx [--like 원본.hwpx]
"""
import os
import sys
import zipfile

from lxml import etree


def pack(src_dir, out, like=None):
    files = []
    for dp, _, fs in os.walk(src_dir):
        for f in fs:
            files.append(os.path.relpath(os.path.join(dp, f), src_dir).replace(os.sep, '/'))
    order = []
    if like:
        order = [n for n in zipfile.ZipFile(like).namelist() if n in files]
    rest = sorted(f for f in files if f not in order)
    order = ['mimetype'] + [n for n in order + rest if n != 'mimetype']
    if 'mimetype' not in files:
        raise SystemExit('mimetype 파일이 없습니다. 올바른 HWPX 폴더인지 확인하세요.')
    with zipfile.ZipFile(out, 'w') as z:
        for n in order:
            mode = zipfile.ZIP_STORED if n == 'mimetype' else zipfile.ZIP_DEFLATED
            z.write(os.path.join(src_dir, n), n, compress_type=mode)
    verify(out)


def verify(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, 'zip 손상'
        first = z.infolist()[0]
        assert first.filename == 'mimetype' and first.compress_type == zipfile.ZIP_STORED, \
            'mimetype이 첫 항목(무압축)이 아님'
        for n in z.namelist():
            if n.endswith(('.xml', '.hpf', '.rdf')):
                etree.fromstring(z.read(n))
    print(f'묶기·검증 완료: {path}')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    like = sys.argv[sys.argv.index('--like') + 1] if '--like' in sys.argv else None
    pack(sys.argv[1], sys.argv[2], like)
