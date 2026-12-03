#!/usr/bin/env python3
"""완성한 HWPX를 사용자에게 보내기 전에 점검한다.

  1) zip 구조: testzip, mimetype 첫 항목·무압축, 모든 XML 파싱
  2) 남은 자리표시 글자: --placeholder 로 준 글자가 남아 있으면 실패
  3) 남은 옛 낱말: --forbid 로 준 글자(이전 차시·이전 학년도 등)가 남아 있으면 실패
  4) 쪽 수 추정: python-hwpx의 estimate_pages (한글과 다를 수 있음, --pages N 이면 비교)

사용: python3 hwpx_check.py 결과.hwpx [--placeholder "제 목" "기관명"] [--forbid 2025학년도] [--pages 2]
필요: pip install lxml python-hwpx
"""
import argparse
import sys
import zipfile

from lxml import etree


def texts(z):
    out = []
    for n in z.namelist():
        if n.startswith('Contents/section') and n.endswith('.xml'):
            root = etree.fromstring(z.read(n))
            out += [t.text for t in root.iter() if etree.QName(t).localname == 't' and t.text]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('path')
    ap.add_argument('--placeholder', nargs='*', default=[])
    ap.add_argument('--forbid', nargs='*', default=[])
    ap.add_argument('--pages', type=int)
    a = ap.parse_args()
    ok = True

    with zipfile.ZipFile(a.path) as z:
        bad = z.testzip()
        first = z.infolist()[0]
        print(f"zip 검사: {'통과' if bad is None else '손상 ' + bad}")
        if not (first.filename == 'mimetype' and first.compress_type == zipfile.ZIP_STORED):
            print('  ✗ mimetype이 첫 항목(무압축)이 아닙니다 → hwpx_pack.py로 다시 묶으세요')
            ok = False
        for n in z.namelist():
            if n.endswith(('.xml', '.hpf', '.rdf')):
                try:
                    etree.fromstring(z.read(n))
                except etree.XMLSyntaxError as e:
                    print(f'  ✗ XML 오류 {n}: {e}')
                    ok = False
        body = texts(z)

    for label, words in (('자리표시', a.placeholder), ('옛 낱말', a.forbid)):
        for w in words:
            hits = [t for t in body if w in t]
            if hits:
                ok = False
                print(f"  ✗ {label} '{w}' {len(hits)}곳 남음: {hits[0][:40]}")
    if a.placeholder or a.forbid:
        print('글자 검사: 끝')

    try:
        from hwpx import HwpxDocument
        from hwpx.layout.pages import estimate_pages
        est = estimate_pages(HwpxDocument.open(a.path))
        msg = f'추정 쪽 수: {est.pages}쪽 (한글 프로그램의 실제 쪽 수와 다를 수 있음)'
        if est.unsupported:
            msg += f' / 계산에 반영 못 한 개체: {est.unsupported}'
        print(msg)
        if a.pages and est.pages != a.pages:
            print(f'  ✗ 목표 {a.pages}쪽과 다릅니다')
            ok = False
    except Exception as e:  # 추정은 참고용이므로 실패해도 멈추지 않는다
        print(f'쪽 수 추정 생략: {e}')

    print('결과:', '통과' if ok else '고칠 곳 있음')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
