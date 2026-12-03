---
name: hwp-toolkit
description: 한글 문서(HWP·HWPX)를 한글 프로그램 없이 읽고, HWP를 HWPX로 바꾸고, 고친 HWPX를 다시 묶어 검증할 때 사용. 학교 공문·가정통신문·보고서·학습지 등 .hwp/.hwpx 파일이 들어오면 다른 작업보다 먼저 이 스킬을 읽는다.
---

# HWP·HWPX 기본 도구

학교 문서는 대부분 한글 파일이다. Claude 작업 공간에는 한글 프로그램이 없으므로, 파일을 읽고 바꾸고 다시 묶는 일을 아래 도구로 한다. 이 스킬은 다른 한글 문서 스킬(hwpx-master, hwpx-report-builder, ai-literacy-worksheet)의 바탕이다.

`scripts/` 안의 도구는 이 SKILL.md와 같은 폴더에 있다. 스킬 폴더 경로를 `$T`로 두고 쓴다.

## 1. 원칙

1. **원본은 건드리지 않는다.** 올라온 파일을 새 작업 폴더로 복사해서 작업한다.
2. **XML은 lxml로만 고친다.** 문자열 치환(`.replace`, 정규식, f-string 조립)으로 XML을 고치지 않는다.
3. **글자(`<hp:t>`)만 바꾸고 구조는 그대로 둔다.** run, 표(`tbl`), `secPr`, `ctrl`을 지우면 쪽 설정·쪽 번호·제목 테두리가 사라진다.
4. **글을 바꾼 문단의 줄 배치 캐시만 지운다.** 바꾼 `<hp:p>`의 직계 `linesegarray`만 삭제한다. 바꾸지 않은 문단의 캐시는 실제 줄 높이 정보라서 지우면 안 된다.
5. **보내기 전에 검증한다.** `hwpx_check.py`를 통과해야 한다. 한글로 직접 열어 보지 못했다는 점과 추정 쪽 수를 사용자에게 알린다.

## 2. 읽기

| 파일 | 방법 |
|---|---|
| HWPX | `python3 $T/scripts/hwpx_text.py 파일.hwpx` — 표 안 글까지 [행,열] 주소와 함께 출력. `--map`이면 sec 직계 문단 인덱스 지도 |
| HWP | `python3 $T/scripts/hwp_text.py 파일.hwp` — 표 안 글까지 출력. `--preview`는 미리보기 텍스트만 |
| HWP 그림 | `olefile`로 `BinData/*` 스트림을 열어 `zlib.decompress(d, -15)` 후 PIL로 저장 |

- `hwp5txt`(pyhwp)는 표 안 글을 자주 놓친다. 표가 많은 공문·지도안은 `hwp_text.py`를 쓴다.
- 이미지 캡처로 받은 명단·표는 글자를 눈으로 옮겨 적게 된다. 이름·숫자는 전달할 때 확인할 목록에 꼭 넣는다.

## 3. HWP → HWPX 변환

HWP(바이너리)를 고쳐야 하면 먼저 HWPX로 바꾼다. 한글은 HWPX를 그대로 연다.

```bash
bash $T/scripts/hwp2hwpx.sh 원본.hwp 작업본.hwpx
```

- 처음 한 번은 neolord0의 hwplib·hwpxlib·hwp2hwpx(Apache-2.0) 소스를 GitHub에서 받아 `javac`로 빌드한다(1~2분, JDK 11 이상 필요). 이후에는 `~/.cache/hwp2hwpx`의 빌드를 다시 쓴다.
- Maven Central이 막힌 환경이 많아서 mvn을 쓰지 않는다. JDK 11+에 없는 `javax.xml.bind`는 스크립트가 표준 Base64로 바꿔 준다.
- 결과물 이름은 원본 이름을 따르되 확장자만 `.hwpx`로 바꾸고, "원본과 같은 .hwp가 아니라 .hwpx이며 한글에서 그대로 열린다"고 알린다.
- HWP를 바이너리 그대로 고치는 방법(레코드 길이·LINE_SEG 보정)은 실수가 잦다. 꼭 .hwp로 돌려줘야 하는 경우가 아니면 변환해서 작업한다.

## 4. HWPX 고치기

```bash
mkdir work && cd work && unzip -q ../작업본.hwpx -d x
```

핵심 파일은 `x/Contents/section0.xml`(본문)과 `x/Contents/header.xml`(글자·문단·테두리 서식)이다.

```python
from lxml import etree
ln = lambda e: etree.QName(e).localname

def drop_lineseg(p):
    """글을 바꾼 문단의 '직계' linesegarray만 지운다."""
    for c in list(p):
        if ln(c) == 'linesegarray':
            p.remove(c)

def set_text(p, *texts):
    """run 구조는 그대로 두고 t 글자만 바꾼다."""
    ts = [t for r in p if ln(r) == 'run' for t in r if ln(t) == 't']
    for t, x in zip(ts, texts):
        t.text = x
    for t in ts[len(texts):]:
        t.text = ''
    drop_lineseg(p)
```

자주 하는 일과 방법:

| 하려는 일 | 방법 |
|---|---|
| 서식은 남기고 내용만 바꾸기 | 참조 문단을 `copy.deepcopy`해서 글자만 바꾼 뒤 끼워 넣는다. 여러 구역을 바꿀 때는 **뒤 구역부터** 처리해야 인덱스가 틀어지지 않는다 |
| 표 안 글 바꾸기 | `tbl > tr > tc > subList > p`까지 내려가 그 p의 t만 바꾼다. 상위 문단의 캐시는 지우지 않는다 |
| 표 행 높이 바꾸기 | 바꾼 **차이(delta)만** 표의 `sz height`와 감싸는 셀의 `cellSz height`에 더한다. 행 높이를 더해 표 높이를 새로 계산하면 줄바꿈으로 늘어난 실제 높이가 사라져 쪽이 어긋난다 |
| 쪽 나누기 고정 | 그 문단에 `pageBreak="1"` |
| 단어가 중간에서 잘리지 않게 | header.xml의 해당 `paraPr > breakSetting`에서 `breakNonLatinWord="KEEP_WORD"`(어절 단위 줄바꿈) |
| 한 어절만 남은 줄 없애기 | 그 문단만 글자 사이 간격(charPr `spacing`)을 -8~+3% 범위에서 조정한다. 문서 전체 글자 크기를 바꾸지 않는다 |
| 미리보기 갱신 | `Preview/PrvText.txt`에 본문 글, `Preview/PrvImage.png`에 1쪽 그림(선택), `Contents/content.hpf`의 `<opf:title>` |

새 문서를 처음부터 만들 때는 `python-hwpx`(`pip install python-hwpx`)의 `HwpxDocument.new()`를 쓴다. 공문서 양식 보고서는 hwpx-report-builder 스킬의 엔진을 쓴다.

## 5. 다시 묶기

```bash
python3 $T/scripts/hwpx_pack.py x 결과.hwpx --like 작업본.hwpx
```

- `mimetype`을 첫 항목에 무압축으로 넣고, 나머지는 원본 zip 순서를 따른다. 이 순서가 틀리면 한글이 파일을 열지 못한다.
- 묶은 뒤 testzip과 모든 XML 파싱을 검사한다.

## 6. 보내기 전 검증

```bash
python3 $T/scripts/hwpx_check.py 결과.hwpx --placeholder "제 목" "기관명" --forbid 2025학년도 --pages 2
```

- `--placeholder`: 양식의 자리표시 글자가 남았는지
- `--forbid`: 이전 차시·이전 학년도·다른 학교 이름 같은 옛 낱말이 남았는지
- `--pages`: python-hwpx의 쪽 수 추정과 목표 쪽 수 비교. 추정치라서 실제 한글과 1쪽 정도 다를 수 있다. 쪽 수가 중요한 문서는 줄 캐시(`vertsize + spacing`) 합으로 쪽 높이를 따로 계산해 여유를 확인한다(ai-literacy-worksheet 2절 참고). A4·여백 20/15/15/15mm, 머리말·꼬리말 15mm인 양식의 본문 높이는 대략 70,000 HWPUNIT(1mm = 283.465)이다.

눈으로 확인해야 하면 header.xml의 테두리·글자 서식을 읽어 HTML 표로 옮기고 헤드리스 크롬으로 찍는다. 글꼴이 달라 줄바꿈이 실제와 다르므로 칸 넘침·쪽 나눔 위치를 보는 용도로만 쓴다.

## 7. 전달할 때

- 파일 이름은 사용자가 정한 이름을 그대로 쓰고, 없으면 `문서 제목(날짜).hwpx`처럼 짓는다.
- 짧게 알린다: 무엇을 바꿨는지, 원본에서 고치지 않고 둔 의심스러운 곳(같은 문장 반복, 다른 학교 전화번호 등), 확인이 필요한 글자(눈으로 옮긴 이름·숫자, 잠정 날짜), 한글로 직접 열어 보지 못했다는 점과 추정 쪽 수.
- 학생 이름·연락처가 든 문서는 작업 폴더 밖으로 내보내지 않는다.
