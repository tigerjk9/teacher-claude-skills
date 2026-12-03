---
name: "ai-literacy-worksheet"
description: "교과서·실험관찰 사진이나 기존 학습지를 받아, 그 차시에 맞춘 초등 과학 AI 리터러시 학습지(HWPX, 정확히 2쪽)를 '생각을 지키는 장치' 틀로 만들 때 사용."
---

# AI 리터러시 과학 학습지 만들기 (HWPX, 2쪽 고정)

교과서·실험관찰 사진, 기존 학습지, 차시명을 받아 **과학 수업이면서 AI 리터러시 수업인 HWPX 학습지**를 만든다.
결과물은 항상 **정확히 2쪽**이어야 한다. 1쪽은 머리~활동 2, 2쪽은 활동 3~정리다.
새 문서를 처음부터 짜지 않는다. **기준 양식 HWPX의 표·서식을 그대로 두고 글과 행 높이만 바꾼다.**

## 0. 준비물 확인

- **기준 양식 HWPX**: 이 스킬 폴더의 `templates/`에 든 양식(5학년 단열, 6학년 전기 안전·절약), 또는 사용자가 첨부한 AI 리터러시 학습지. `templates/` 양식은 행 높이와 성찰 장치가 이미 반영된 완성본이므로, 쓰기 전에 `templates/README.md`를 읽고 2절 3번(행 높이 조정)은 건너뛰며 쪽 높이는 그 README의 방법으로 확인한다.
  - 둘 다 없으면 양식 파일을 첨부해 달라고 한 줄로 요청한다. 양식 없이 새로 그리지 않는다.
  - 아래 2절의 행 높이·구조 메모는 이 기준 양식에 맞춘 값이다. 다른 양식을 쓰면 3절 2번의 구조 덤프로 값을 다시 확인한다.
- HWPX 다루기의 공통 원칙과 묶기·검증 도구는 hwp-toolkit 스킬을 따른다.
- **차시 자료**: 교과서·실험관찰 사진, 기존 학습지 이미지, 또는 차시명. 이미지에서 학년, 단원, 차시, 쪽수, 핵심 개념, 활동(조사·표현·평가)을 읽어 낸다.
- 질문 없이 바로 만든다. 학년·차시가 이미지에 없을 때만 묻는다.

## 1. 학습지 틀 (양식의 8개 덩어리 — 순서 고정)

| 순서 | 덩어리 | 들어갈 내용 | AI 리터러시 장치 |
|---|---|---|---|
| 0 | 주제 박스 | 'AI와 함께 찾는(지키는) ○○' (15자 내외) | — |
| 1 | 단원·탐구질문·이름 | 단원: 'N학년 과학 · 단원 · 차시 활동' / 탐구질문: 'AI가 알려 준 ○○, 어떻게 믿고 확인할 수 있을까?' / 이름 줄 학년 숫자 바꾸기 | 탐구질문 자체가 의심하는 힘 |
| 2 | 핵심아이디어 열기 | 핵심아이디어 1문장(2줄 이내) → 빈칸 채우기로 **확인 기준 ㉠㉡㉢** 만들기 → 생각 더하기(AI의 그럴듯한 틀린 말) → 나의 판정 | **기준으로 확인**, **수용 판단** |
| 3 | 활동 1 · 내 생각 먼저! | AI에게 묻기 전에 주변에서 직접 찾기(찾은 것 / 내 추측 / 관련 기준 / 확신 정도) | **내 생각 먼저** |
| 4 | 활동 2 · AI에게 똑똑하게 질문하기 | 막연한 질문 ⇨ 구체적 질문 예시, 개선된 질문 칸, 질문 바람개비 점검 | **질문 다듬기** |
| 5 | 활동 3 · AI의 답, 내 눈으로 확인하기 (**2쪽 시작**) | AI가 말한 예 / 까닭(핵심만) / 판정 ○△× / 확인 방법·근거 한 줄 | **기준으로 확인** |
| 6 | 활동 4 · 내 말로 정리하고 공유하기 | ① 기준별로 묶어 내 말로 한 문장 → 점검 줄 → ② 다른 모둠 공유(새로 안 점 / 궁금한 점·질문) | **내 말로 정리** |
| 7 | 정리 · 핵심아이디어로 돌아가기 | 이어 쓰기 문장(차시의 결론 문장으로 끝맺음) + AI 사용 자기 점검 3줄 | 성찰 |

### 내용 설계 원칙

- **확인 기준 ㉠㉡㉢**은 그 차시의 핵심 개념 3가지로 정하고, 활동 1·3·4·정리까지 계속 같은 기준을 쓴다.
  - 예: 전자석 → 켜고 끄기/세기 조절/극 바꾸기, 전기 안전·절약 → 물기 조심/과열 조심/낭비 막기, 단열 → 전도 막기/대류 막기/복사 막기
  - 기준 문장은 학생이 빈칸 하나를 채워 완성하게 쓴다. 빈칸 답이 그 차시 핵심 용어가 되게 한다.
- **생각 더하기의 AI 말**은 '그럴듯하게 틀린 말'로, 학생이 흔히 가진 오개념을 고른다. ㉠㉡㉢ 중 하나로 따지면 틀렸음을 알 수 있어야 한다.
  - 좋은 예: '냉장고 메모 자석도 전자석', '전원만 끄면 플러그가 꽂혀 있어도 전기를 안 씀(대기 전력)', '패딩은 스스로 열을 만듦'
  - 맞는 사실을 끌어와 AI 말을 정당화하기 쉬운 문장일수록 좋다(아래 '다시 보기' 장치와 짝).
- 교과서에 표현 활동(과학 글쓰기·그림·역할놀이)이나 평가 문항이 있으면 활동 4·정리에 녹인다. 교과서 질문(예: '~해야 하는 까닭을 써 봅시다')은 정리 이어 쓰기의 마지막 문장으로 넣는다.
- 학생용 말투(~해 봅시다, ~했나요?)를 쓰고, 해당 학년 교과서 용어 수준을 넘지 않는다.

### 수업 성찰에서 나온 필수 장치 (전자석 수업 후 반영 — 빼지 말 것)

1. **질문 바람개비** (활동 2 점검 줄): `✔ 질문 바람개비: □ 누가  □ 언제  □ 어디서  □ 무엇을  □ 어떻게  □ 왜(까닭)`. 예시 질문에 '언제'(계절·때)가 드러나게 쓴다.
2. **다시 보기** (나의 판정 칸 2줄):
   - `□ 맞다  □ 틀리다    사용한 기준: ㉠ ㉡ ㉢    까닭 :`
   - `↳ 다시 보기: AI 말에 맞춰 준 까닭은 아닌가요? 반대 증거도 찾아봐요.`
   - 까닭: 맞는 사실을 끌어와 AI 말을 맞춰 주는 아이가 가장 위험하다.
3. **검색 말고 다른 확인 방법** (활동 3):
   - 안내: `■ AI의 답을 판정할 때, 검색 말고 다른 확인 방법도 꼭 하나 골라 봅시다.`
   - 열 제목: `확인 방법 · 근거 한 줄 (○도 쓰기)`
   - 칸: `㉠㉡㉢ / 교과서·○○·○○·검색` (차시에 맞게: 공공기관·실물·실험 등)
   - 설명 줄: `※ ○ 확인됨  △ 더 알아봐야 함  × 틀림 — ○에도 근거 한 줄! 검색 화면의 AI 요약도 AI예요.`
   - 정리 자기 점검 2번: `검색 말고 다른 방법으로도 AI의 답을 확인했나요?`

## 2. ★ 2쪽으로 딱 떨어지게 하기

기준 양식은 1쪽·2쪽 모두 거의 꽉 차 있다(본문 높이 70,018 중 약 69,500 사용). 다음 4가지를 **모두** 지킨다.

1. **쪽 나눔 고정**: 활동 3 박스 문단(sec 직계 [5])에 `pageBreak="1"`을 넣는다. 1쪽에 여유가 있어도 활동 3은 항상 2쪽 맨 위에서 시작한다.
2. **문장 길이**: 각 문장은 원본 자리의 글자 수(공백 포함) ±3자 안에서 쓴다. 대략적인 한 줄 한계(공백 포함):
   - 확인 기준 문장 칸(11pt): **44자 이내**. 빈칸 괄호 안 공백 10~16칸 포함
   - 생각 더하기 AI 말: 'AI : “…”' 전체 **44자 이내**
   - ■ 안내 문장(전체 폭, 굵게): **45자 이내**
   - 핵심아이디어 본문: 2줄, **62자 이내**
   - 표 머리글은 원본 머리글 글자 수 이하(좁은 칸은 9자 이내)
   - 활동 3 확인 방법 칸(9.5pt): `㉠㉡㉢ / ` 뒤 한글 11자 이내
   - 정리 이어 쓰기 문장: 원본(약 170자, 4줄) 이하
3. **늘어난 줄은 행 높이에 미리 반영하고, 쓰기 칸을 조금씩 줄여 상쇄한다** (아래 fit2 코드):
   - 판정 칸 2줄 → 행 2300→2900
   - 1쪽 줄이기: 활동 2 '개선된 질문' 4795→4100, 활동 1 쓰기 칸 2566→2300
   - 2쪽 줄이기: 활동 3 판정 칸 2300→2200, 활동 4 공유 칸 2466→2300, 자기 점검 2166→2066
   - 활동 4 점검 줄은 맨 끝 빈 문단(600) 자리를 대신하므로 +634를 박스 높이에 더한다.
   - 쓰기 칸은 2000(약 7mm) 아래로 줄이지 않는다. 더 필요하면 문장을 줄인다.
4. **쪽 높이 계산 → 여유 확인**: 원본 최상위 문단의 줄 캐시(vertsize+spacing, 쪽의 마지막 문단은 spacing 제외)에 바꾼 만큼(delta)을 더해 쪽마다 합계를 낸다. **두 쪽 모두 여유 1,000(약 한 줄) 이상**이어야 한다. 모자라면 전달하지 말고 문장·칸을 더 줄인다.
   - 참고 결과(전기·단열 학습지): 1쪽 68,702(여유 1,316), 2쪽 68,986(여유 1,032)

⚠ 표 높이를 행 값으로 **다시 계산하지 않는다.** 원본 sz에는 글자 줄바꿈으로 늘어난 실제 높이가 들어 있고 cellSz는 작은 값이다(예: 활동 3 표 sz 12014 vs 행 합 10700, 정리 이어 쓰기 6662 vs 4200). 다시 계산하면 높이가 쓸려 쪽 계산이 틀어진다. **바꾼 만큼(delta)만** 안쪽 표 sz → 박스 본문 칸 cellSz → 박스 표 sz에 더한다.

## 3. 제작 절차

1. 양식 HWPX를 새 빈 폴더에 풀기(`unzip`). `Contents/section0.xml`, `Preview/PrvText.txt`, `Preview/PrvImage.png`를 확인한다.
2. lxml로 구조를 덤프해 8개 덩어리 위치(sec 직계 문단 0~7)와 각 표의 셀 주소·글자 run(charPrIDRef)을 확인한다. 아래 '구조 메모'와 다르면 실제 구조를 따른다.
3. 빌드 스크립트로 글을 바꾼다. 그다음 `tree.write` 직전에 fit2 코드를 실행해 2쪽에 맞추고 쪽 여유를 출력·검증한다.
4. 빌드 후 남은 이전 차시 낱말(예: '전자석', 이전 학년)을 검색해 0건인지 확인한다.
5. 미리보기 렌더(쪽별 A4 상자로 나눈 HTML → 크롬 헤드리스 스크린샷)로 칸 넘침과 쪽 나눔 위치를 눈으로 확인한다. 그 1쪽 부분을 PrvImage.png(724×1024 이내, 64색으로 줄이기)로, 본문 텍스트를 PrvText.txt로 바꾼다. content.hpf의 `<opf:title>`도 새 주제로 바꾼다.
6. 원본 zip의 파일 순서 그대로 다시 묶는다. `mimetype`은 맨 앞, 압축 없이(ZIP_STORED) 넣는다. `testzip()`과 XML 파싱을 검증한다.
7. 파일 이름: `주제(N학년 과학).hwpx`. SendUserFile로 보낸다.

### 구조 메모 (기준 양식)

- sec 직계 문단: [0] 주제 표(1×2, 제목은 셀(1,0)) [1] 단원/탐구질문/이름 표(3×2, 값은 열 1) [2]~[7] 덩어리 박스 표(4×1: 행1 제목 띠, 행3 본문 subList)
- [2] 본문 subList: p0 핵심아이디어 표(1×1, run 2개: 라벨+본문) / p1 안내(run 2개) / p2 기준 표(4×2) / p3 생각 더하기·판정 표(2×2) / p4 빈 문단
- [3] 본문: p0 안내 / p1 찾기 표(4×4) / p2 빈 문단
- [4] 본문: p0 안내 / p1 예시·개선된 질문 표(2×2) / p2 점검 줄 / p3 빈 문단
- [5] 본문: p0 안내 / p1 판정 표(5×4) / p2 설명 줄 / p3 빈 문단
- [6] 본문 원래 순서: ①안내, 공유 표(3×3), ②안내, 정리 표(4×3), 빈 문단 → **①안내, 정리 표, 점검 줄, ②안내, 공유 표 순으로 바꿔 끼운다**(점검 줄은 [4]의 점검 줄을 복제)
- [7] 본문: p0 안내 / p1 이어 쓰기 표(1×1) / p2 안내 / p3 자기 점검 표(4×2)

### 빌드 스크립트 틀 (python3 -I, lxml)

```python
import copy, sys, os, shutil
from lxml import etree
SRC, OUT_DIR = sys.argv[1], sys.argv[2]          # SRC: 양식을 푼 폴더
HP='{http://www.hancom.co.kr/hwpml/2011/paragraph}'
ln=lambda e: etree.QName(e).localname
if os.path.exists(OUT_DIR): shutil.rmtree(OUT_DIR)
shutil.copytree(SRC, OUT_DIR)
sp=os.path.join(OUT_DIR,'Contents','section0.xml')
tree=etree.parse(sp); sec=tree.getroot(); top=list(sec)

def drop_ls(p):                      # 바꾼 문단의 '직계' linesegarray만 지운다
    for c in list(p):
        if ln(c)=='linesegarray': p.remove(c)
def runs_t(p):
    return [[c for c in r if ln(c)=='t'][0] for r in p.findall(HP+'run') if any(ln(c)=='t' for c in r)]
def set_p(p,*texts):                 # run 구조는 그대로, t 글자만 바꾼다
    ts=runs_t(p); assert len(ts)>=len(texts)
    for t,x in zip(ts,texts): t.text=x
    for t in ts[len(texts):]: t.text=''
    drop_ls(p)
def box_body(i):
    tbl=next(top[i].iter(HP+'tbl'))
    return tbl.findall(HP+'tr')[3].find(HP+'tc').find(HP+'subList')
def box_title(i,text):
    tbl=next(top[i].iter(HP+'tbl'))
    set_p(tbl.findall(HP+'tr')[1].find(HP+'tc').find(HP+'subList').find(HP+'p'),text)
def cell_p(tbl,col,row,k=0):
    for tc in tbl.iter(HP+'tc'):
        a=tc.find(HP+'cellAddr')
        if a.get('colAddr')==str(col) and a.get('rowAddr')==str(row) and tc.getparent().getparent() is tbl:
            return tc.find(HP+'subList').findall(HP+'p')[k]
    raise KeyError((col,row))
def set_cell(tbl,col,row,text): set_p(cell_p(tbl,col,row),text)
def inner_tbls(sub):
    return [next(p.iter(HP+'tbl')) for p in sub.findall(HP+'p') if p.find('.//'+HP+'tbl') is not None]

# --- 내용 교체 예 ---
# set_cell(next(top[0].iter(HP+'tbl')),1,0,'AI와 함께 찾는 생활 속 단열')
# box_title(2,'핵심아이디어 열기 · …')
# 판정 칸 '다시 보기' 줄:
# th=inner_tbls(box_body(2))[2]; jp=cell_p(th,1,1)
# set_p(jp,'□ 맞다  □ 틀리다    사용한 기준: ㉠ ㉡ ㉢    까닭 :')
# jp2=copy.deepcopy(jp); set_p(jp2,'↳ 다시 보기: …'); jp.addnext(jp2)
# 개선된 질문 칸 4795→4100 (칸·표 sz 모두 -695):
# a2=inner_tbls(box_body(4))[0]; row=a2.findall(HP+'tr')[1]
# for tc in row.findall(HP+'tc'): tc.find(HP+'cellSz').set('height','4100')
# sz=a2.find(HP+'sz'); sz.set('height',str(int(sz.get('height'))-695))
# 활동 4 순서 바꾸기:
# sub=box_body(6); p1,p_share,p2,p_expr,p_end=sub.findall(HP+'p')
# chk=copy.deepcopy(box_body(4).findall(HP+'p')[2]); set_p(chk,'    ✔ …')
# for p in (p1,p_share,p2,p_expr,p_end): sub.remove(p)
# for p in (p1,p_expr,chk,p2,p_share): sub.append(p)

# === fit2: 2쪽 고정 (tree.write 직전) ===
PAGE_BODY=70018; SLACK_MIN=1000
_orig=etree.parse(os.path.join(SRC,'Contents','section0.xml')).getroot()
_box_delta={}
def set_row_h(box_i,tbl,row_idxs,h):
    d=0; trs=tbl.findall(HP+'tr')
    for r in row_idxs:
        tcs=trs[r].findall(HP+'tc')
        old=max(int(tc.find(HP+'cellSz').get('height')) for tc in tcs)
        for tc in tcs: tc.find(HP+'cellSz').set('height',str(h))
        d+=h-old
    sz=tbl.find(HP+'sz'); sz.set('height',str(int(sz.get('height'))+d))
    drop_ls(tbl.getparent().getparent())
    _box_delta[box_i]=_box_delta.get(box_i,0)+d
th=inner_tbls(box_body(2))[2]
if len(cell_p(th,1,1).getparent().findall(HP+'p'))>=2: set_row_h(2,th,[1],2900)
_box_delta[4]=_box_delta.get(4,0)+(4100-4795)          # 개선된 질문 칸을 줄였다면
set_row_h(3,inner_tbls(box_body(3))[0],[1,2,3],2300)
set_row_h(5,inner_tbls(box_body(5))[0],[1,2,3,4],2200)
set_row_h(6,next(box_body(6).findall(HP+'p')[4].iter(HP+'tbl')),[1,2],2300)  # 순서 바꾼 뒤 공유 표
set_row_h(7,inner_tbls(box_body(7))[1],[1,2,3],2066)
_box_delta[6]=_box_delta.get(6,0)+(1234-600)           # 빈 문단 자리의 점검 줄
for i,d in _box_delta.items():
    b=next(top[i].iter(HP+'tbl')); cs=b.findall(HP+'tr')[3].find(HP+'tc').find(HP+'cellSz')
    cs.set('height',str(int(cs.get('height'))+d))
    sz=b.find(HP+'sz'); sz.set('height',str(int(sz.get('height'))+d))
    drop_ls(top[i])
top[5].set('pageBreak','1')                              # 활동 3은 항상 2쪽 맨 위
def page_h(idx):
    tot=0
    for k,i in enumerate(idx):
        l=list(_orig)[i].find(HP+'linesegarray')[0]
        tot+=int(l.get('vertsize'))+(int(l.get('spacing')) if k<len(idx)-1 else 0)+_box_delta.get(i,0)
    return tot
p1,p2=page_h([0,1,2,3,4]),page_h([5,6,7])
print('1쪽 여유',PAGE_BODY-p1,'/ 2쪽 여유',PAGE_BODY-p2)
assert min(PAGE_BODY-p1,PAGE_BODY-p2)>=SLACK_MIN, '쪽 여유 부족 — 문장·칸을 더 줄일 것'

tree.write(sp, xml_declaration=True, encoding='UTF-8', standalone=True)
```

금지: XML을 문자열 치환으로 고치기, run·표·secPr 지우기, 바꾸지 않은 문단의 linesegarray 지우기, 표 높이를 행 값으로 다시 계산하기.

### 미리보기 렌더 (검증용)

header.xml의 borderFill(배경색·테두리), charPr(크기·색·굵기), paraPr(정렬)을 읽어 표를 HTML `<table>`로 옮긴다(HWPUNIT ÷ 283.465 = mm, 공백은  ). `pageBreak="1"` 문단에서 새 A4 상자(210×297mm)를 시작하고, `google-chrome --headless=new --no-sandbox --screenshot --window-size=794,2260`으로 찍는다. 글꼴이 한컴 글꼴과 달라 빈칸 길이·양쪽 정렬은 실제와 다르게 보일 수 있다. 칸 넘침과 쪽 나눔 위치 확인 용도로만 쓴다. 실제 2쪽 여부는 fit2의 쪽 여유 계산으로 판단한다.

## 4. 전달

- 결과는 짧게: 차시와 연결한 부분(확인 기준, 생각 더하기 AI 말과 그 오개념, 차시 활동 반영 위치), 빈칸 예시 답, 원본 학습지에서 넣지 않은 요소와 함께 쓰는 법.
- 쪽 여유(1쪽·2쪽)를 한 줄로 알리고, 한글 프로그램으로 직접 열어 보지는 못했음을 밝힌다.