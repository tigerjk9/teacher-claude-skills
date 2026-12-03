"""공문서 양식 보고서 HWPX 엔진: 서식(Builder) + 인쇄용 그래프 + 쪽 배치 추정.

학교 결과보고서(설문 결과, 교육과정 평가, 사업 결과 등)를 한글 공문서 모양으로
처음부터 만든다. 번호체계 □ ○ - ※, HY헤드라인M 제목, 휴먼명조 본문, 맑은 고딕 표.

    from report_engine import Builder, analyze, chart_bars
    b = Builder()
    b.title(['2026학년도 ○○ 결과 보고'], '2026. 12. 3.(목)  ○○초등학교')
    b.chapter('Ⅰ', '개 요')
    b.box('2026학년도 운영 결과를 평가함', '목 적:')
    pages, gaps = analyze(b, verbose=True)
    b.d.save('결과.hwpx')

필요: pip install python-hwpx matplotlib
"""
import warnings

warnings.filterwarnings('ignore')
import matplotlib  # noqa: E402

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager as fm  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from hwpx import HwpxDocument  # noqa: E402
from hwpx.layout.pages import estimate_pages  # noqa: E402

# 그래프 한글 글꼴: 설치된 Noto Sans CJK를 찾아 등록한다.
for _f in fm.findSystemFonts():
    if 'NotoSansCJK' in _f and _f.endswith('.ttc'):
        fm.fontManager.addfont(_f)
_names = {f.name for f in fm.fontManager.ttflist}
plt.rcParams['font.family'] = next((n for n in ('Noto Sans CJK KR', 'Noto Sans CJK JP', 'NanumGothic',
                                                'Malgun Gothic', 'AppleGothic') if n in _names), 'sans-serif')

MM = 283.465                                   # 1mm = 283.465 HWPUNIT
HEAD, BODY, GOTH = 'HY헤드라인M', '휴먼명조', '맑은 고딕'
NAVY, MID, GRAY, LGRAY, INK = '#1F3864', '#8EA9DB', '#A6A6A6', '#D9D9D9', '#262626'
# 수준: (크기 pt, 왼쪽 mm, 내어쓰기 mm, 문단 위 pt, 글꼴, 기호)
LV = {'box': (15, 0.0, 5.6, 7, BODY, '□'), 'cir': (14, 3.0, 5.2, 3, BODY, '○'),
      'dash': (13, 8.2, 3.6, 2, BODY, '-'), 'note': (11, 3.0, 4.6, 2, GOTH, '※')}


class Builder:
    """ls: 본문 줄 간격(%), rh: 표 행 높이(mm). 용지 A4, 여백 좌우 20·위아래 15·머리말/꼬리말 10mm."""

    def __init__(self, ls=160, rh=7.5):
        self.ls, self.rh = ls, rh
        self.d = HwpxDocument.new()
        self.d.page.set_margins(left=int(20 * MM), right=int(20 * MM), top=int(15 * MM), bottom=int(15 * MM),
                                header=int(10 * MM), footer=int(10 * MM))
        self.meta = [('first', 0, 10)]          # 문단별 (종류, 개체 높이, 글자 크기) - 쪽 배치 추정용
        self.tno = self.fno = 0
        first = self.d.paragraphs[0]
        first.line_spacing = 100
        for r in first.runs:
            r.set_format(size=1)

    # ---- 문단 ----
    def p(self, parts, *, size, font, align='JUSTIFY', left=0.0, hang=0.0, before=0, after=0, ls=None,
          keep=False, color=None):
        p = self.d.add_paragraph('', include_run=False)
        for txt, bold in parts:
            p.add_run(txt, bold=bold, size=size, font=font, color=color)
        p.alignment = align
        p.indent_left_mm = left
        p.first_line_indent_mm = -hang if hang else 0
        p.spacing_before_pt, p.spacing_after_pt = before, after
        p.line_spacing = ls or self.ls
        if keep:
            p.keep_with_next = True
        self.meta.append(('text', 0, size))
        return p

    def item(self, lv, text, label=None, keep=False):
        size, left, hang, before, font, sym = LV[lv]
        parts = [(sym + ' ', False)]
        if label:
            parts.append((label, True))
            if text:
                parts.append((' ' + text, False))
        else:
            parts.append((text, False))
        return self.p(parts, size=size, font=font, left=left, hang=hang, before=before, keep=keep,
                      color=INK if lv == 'note' else None)

    def box(self, text, label=None, keep=False):
        """□ 항목. label은 굵게(예: '목 적:'). 표·그림 바로 앞이면 keep=True."""
        return self.item('box', text, label, keep)

    def cir(self, text, label=None):
        return self.item('cir', text, label)

    def dash(self, text):
        return self.item('dash', text)

    def note(self, text):
        return self.item('note', text)

    def _anchor(self, before=0, after=0, keep=False):
        p = self.d.paragraphs[-1]               # 방금 넣은 표·그림을 담은 문단
        p.spacing_before_pt, p.spacing_after_pt, p.line_spacing = before, after, 100
        if keep:
            p.keep_with_next = True

    # ---- 제목·요약·대제목 ----
    def title(self, lines, date_org, h=32):
        """문서 제목 상자(위아래 남색 굵은 선) + 오른쪽 날짜·기관."""
        t = self.d.add_table(1, 1)
        t.set_borders(color=NAVY, border_width_mm=0.12)
        t.set_borders(sides=('top', 'bottom'), color=NAVY, border_width_mm=0.7, inner=False)
        t.set_borders(sides=('left', 'right'), color='#FFFFFF', border_width_mm=0.12, inner=False)
        t.set_cell_text(0, 0, '\n'.join(lines), split_paragraphs=True)
        t.set_row_heights([int(h * MM)])
        c = t.cell(0, 0)
        c.vertical_alignment = 'CENTER'
        for pp in c.paragraphs:
            pp.alignment, pp.line_spacing = 'CENTER', 140
            for r in pp.runs:
                r.set_format(size=20, bold=False)
                r.set_font(HEAD)
        self._anchor(after=2)
        self.meta.append(('table', int(h * MM), 20))
        self.p([(date_org, False)], size=11, font=GOTH, align='RIGHT', before=2, after=4, ls=130)

    def summary(self, lines, h=38):
        """[요 약] 회색 상자. lines는 ○ 없이 문장만."""
        s = self.d.add_table(1, 1)
        s.set_borders(color='#7F7F7F', border_width_mm=0.12)
        s.set_cell_shading(0, 0, '#F2F2F2')
        s.set_cell_text(0, 0, '\n'.join(['[요 약]'] + ['○ ' + x for x in lines]), split_paragraphs=True)
        for i, pp in enumerate(s.cell(0, 0).paragraphs):
            pp.line_spacing = 150
            pp.alignment = 'CENTER' if i == 0 else 'JUSTIFY'
            if i:
                pp.indent_left_mm, pp.first_line_indent_mm = 2, -5.2
            for r in pp.runs:
                r.set_format(size=13, bold=(i == 0))
                r.set_font(HEAD if i == 0 else BODY)
        self._anchor(before=2, after=4)
        self.meta.append(('table', int(h * MM), 13))

    def chapter(self, num, title):
        """대제목: 남색 칸에 흰 번호(Ⅰ, Ⅱ, 붙임) + 제목 + 아래 남색 선."""
        t = self.d.add_table(1, 2)
        t.set_column_widths([9 if len(num) <= 1 else 14, 161 if len(num) <= 1 else 156])
        t.set_borders(color='#FFFFFF', border_width_mm=0.12)
        t.set_borders(sides=('bottom',), color=NAVY, border_width_mm=0.5, inner=False)
        t.set_cell_shading(0, 0, NAVY)
        t.set_cell_text(0, 0, num)
        t.set_cell_text(0, 1, title)
        t.set_row_heights([int(9 * MM)])
        t.page_split = 'NONE'
        for c, col in ((0, '#FFFFFF'), (1, '#000000')):
            cell = t.cell(0, c)
            cell.vertical_alignment = 'CENTER'
            for pp in cell.paragraphs:
                pp.alignment, pp.line_spacing = ('CENTER' if c == 0 else 'LEFT'), 100
                for r in pp.runs:
                    r.set_format(size=16, bold=(c == 0), color=col)
                    r.set_font(HEAD)
        self._anchor(before=12, after=4, keep=True)
        self.meta.append(('table', int(9 * MM), 16))

    # ---- 표·그림 ----
    def caption(self, kind, title, unit=None):
        """<표 n> / <그림 n> 제목. 번호는 자동."""
        if kind == '표':
            self.tno += 1
            n = self.tno
        else:
            self.fno += 1
            n = self.fno
        parts = [(f'<{kind} {n}> {title}', True)] + ([(f'  (단위: {unit})', False)] if unit else [])
        self.p(parts, size=11, font=GOTH, align='CENTER', before=6, after=2, ls=130, keep=True)

    def source(self, text):
        self.p([(f'자료: {text}', False)], size=9, font=GOTH, align='RIGHT', before=1, after=6, ls=130,
               color='#595959')

    def figure(self, path, w_mm, h_mm):
        with open(path, 'rb') as f:
            self.d.add_picture(f.read(), 'png', width_mm=w_mm, height_mm=h_mm, alignment='CENTER')
        self._anchor(keep=True)
        self.meta.append(('pic', int(h_mm * MM), 10))

    def table(self, header, rows, widths, *, align=None, bold_rows=(), bold_cells=(), shade=None, size=10,
              merges=(), row_off=0.0):
        """widths 합계 170(mm). align: 열마다 'CENTER'|'LEFT'. shade(r, c, v) -> 색 또는 None.
        merges: (시작행, 시작열, 끝행, 끝열), 머리글 행 = 0."""
        row_h = self.rh + row_off
        t = self.d.add_table(len(rows) + 1, len(header))
        t.set_column_widths(widths)
        t.set_borders(color='#7F7F7F', border_width_mm=0.12)
        t.set_borders(sides=('left', 'right'), color='#FFFFFF', border_width_mm=0.12, inner=False)
        t.set_borders(sides=('top',), color='#000000', border_width_mm=0.4, inner=False)
        t.set_borders(sides=('bottom',), color='#000000', border_width_mm=0.4, inner=False)
        for c, h in enumerate(header):
            t.set_cell_text(0, c, h)
            t.set_cell_shading(0, c, '#D9E1F2')
        for r, row in enumerate(rows, start=1):
            for c, v in enumerate(row):
                t.set_cell_text(r, c, str(v))
                col = shade(r - 1, c, v) if shade else None
                if col:
                    t.set_cell_shading(r, c, col)
        t.set_row_heights([int(row_h * MM)] * (len(rows) + 1))
        for r in range(len(rows) + 1):
            for c in range(len(header)):
                cell = t.cell(r, c)
                cell.vertical_alignment = 'CENTER'
                for pp in cell.paragraphs:
                    pp.alignment = 'CENTER' if r == 0 else (align[c] if align else 'LEFT')
                    pp.line_spacing = 130
                    for run in pp.runs:
                        run.set_format(size=size, bold=(r == 0 or (r - 1) in bold_rows or (r - 1, c) in bold_cells))
                        run.set_font(GOTH)
        for m in merges:
            t.merge_cells(*m)
        t.set_header_rows(1, repeat=True)       # 쪽이 넘어가면 제목 줄 반복
        t.set_treat_as_char(False)
        t.page_split = 'CELL'                   # 쪽 끝에서 행 단위로 나눔
        t.set_out_margins(top=int(1 * MM), bottom=int(4 * MM))   # 표 아래 글자와 4mm 띄움
        self._anchor(after=2)
        self.meta.append(('table', int(row_h * MM) * (len(rows) + 1), size))
        return t


def heat(v):
    """비율(%) 값 칸의 음영: 진할수록 큼."""
    return '#FFFFFF' if v < 15 else '#EEF2F9' if v < 30 else '#D9E1F2' if v < 45 else '#B4C6E7' if v < 60 else '#8EA9DB'


# ---- 인쇄용 그래프 (남색·회색, 글자 9pt) ----
FS = 9


def _fig(w_mm, h_mm):
    return plt.figure(figsize=(w_mm / 25.4, h_mm / 25.4), dpi=220)


def chart_bars(path, w_mm, h_mm, data, unit='%'):
    """가로 막대. data: [(항목, 값, 인원 또는 None)] 내림차순. 1위만 남색."""
    fig = _fig(w_mm, h_mm)
    ax = fig.add_axes([0.3, 0.04, 0.62, 0.92])
    n = len(data)
    top = max(v for _, v, _ in data)
    for i, (lab, v, k) in enumerate(data):
        ax.barh(n - 1 - i, v, height=0.62, color=NAVY if i == 0 else GRAY)
        txt = f'{v:.1f}{unit}' + (f' ({k}명)' if k is not None else '')
        ax.text(v + top * 0.01, n - 1 - i, txt, va='center', fontsize=FS - 0.5,
                fontweight='bold' if i == 0 else 'normal', color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels([d[0] for d in data][::-1], fontsize=FS)
    ax.set_xlim(0, top * 1.25 if unit != '%' else 100)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xticks([])
    for sp in ('top', 'right', 'bottom'):
        ax.spines[sp].set_visible(False)
    ax.spines['left'].set_color('#BFBFBF')
    ax.tick_params(length=0)
    fig.savefig(path, dpi=220)
    plt.close(fig)


def chart_stacked(path, w_mm, h_mm, groups, legend):
    """쟁점별 100% 누적 막대.
    groups: [(쟁점, [(대상 라벨, [(보기, 인원, tone)])])], tone 1=변경안(남색) 0.5=절충(연파랑) 0=현행(회색).
    legend: tone 1·0.5·0 순서의 설명 3개."""
    col = {1: NAVY, 0.5: MID, 0: LGRAY}
    fig = _fig(w_mm, h_mm)
    ax = fig.add_axes([0.3, 0.11, 0.69, 0.88])
    y = 0.0
    for gi, (issue, bars) in enumerate(groups):
        y -= 0.6 if gi else 0
        for bi, (grp, segs) in enumerate(bars):
            n = sum(k for _, k, _ in segs)
            left = 0
            for name, k, tone in segs:
                w = k / n * 100
                if w > 0:
                    ax.barh(y, w, left=left, height=0.72, color=col[tone], edgecolor='white', lw=0.8)
                    lab = f'{name} {w:.1f}%' if w >= 24 else (f'{w:.0f}%' if w >= 7 else '')
                    ax.text(left + w / 2, y, lab, ha='center', va='center', fontsize=FS - 1,
                            color='white' if tone == 1 else INK, fontweight='bold' if tone == 1 else 'normal')
                left += w
            ax.text(-1.5, y, grp, ha='right', va='center', fontsize=FS)
            if bi == 0:
                ax.annotate(issue, xy=(0.012, y), xycoords=('figure fraction', 'data'), ha='left', va='center',
                            fontsize=FS, fontweight='bold')
            y -= 1
    ax.set_xlim(0, 100)
    ax.set_ylim(y + 0.4, 0.6)
    ax.axis('off')
    fig.legend([Patch(color=NAVY), Patch(color=MID), Patch(color=LGRAY)], legend, loc='lower center', ncol=3,
               frameon=False, fontsize=FS - 1.5, bbox_to_anchor=(0.6, 0.0), handlelength=1.0, handleheight=0.8,
               columnspacing=1.2, handletextpad=0.4)
    fig.savefig(path, dpi=220)
    plt.close(fig)


# ---- 쪽 배치 추정: 쪽별 아래 빈칸(mm) ----
BODY_H = int((297 - 15 - 15 - 10 - 10) * MM)


def analyze(b, verbose=False):
    """(쪽 수, {쪽번호: 아래 빈칸 mm}). 표가 다음 쪽으로 이어지는 쪽은 꽉 찬 것으로 본다."""
    est = estimate_pages(b.d)
    assert not est.unsupported, est.unsupported
    paras, meta = b.d.paragraphs, b.meta
    assert len(est.lines) == len(paras) == len(meta)
    bottoms, starts = {}, []
    for ls, (kind, h, size) in zip(est.lines, meta):
        starts.append(ls[0].page if ls else None)
        for j, ln in enumerate(ls):
            bot = ln.vertpos + (h if kind == 'pic' and j == 0 else int(size * 100 * (1.0 if kind == 'table' else 1.15)))
            bottoms[ln.page] = max(bottoms.get(ln.page, 0), bot)
    full = set()
    for i, m in enumerate(meta):
        if m[0] == 'table' and starts[i] is not None:
            nxt = next((s for s in starts[i + 1:] if s is not None), None)
            if nxt is not None and nxt > starts[i]:
                full.add(starts[i])
    gaps = {pg: (BODY_H - (BODY_H if pg in full else bottoms.get(pg, 0))) / MM for pg in range(est.pages)}
    if verbose:
        for pg, g in gaps.items():
            k = next((i for i, s in enumerate(starts) if s == pg + 1), None)
            nxt = (paras[k].text or meta[k][0])[:30] if k is not None else '-'
            print(f'{pg + 1}쪽: 아래 빈칸 {g:5.1f}mm | 다음 쪽 시작: {nxt}')
    return est.pages, gaps
