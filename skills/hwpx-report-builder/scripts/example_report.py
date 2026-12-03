#!/usr/bin/env python3
"""report_engine 사용 예: 가상의 학교 설문 결과보고서(수치는 모두 지어낸 예시).

사용: python3 example_report.py [출력.hwpx]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from report_engine import Builder, analyze, chart_bars, chart_stacked, heat  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else '예시_설문결과보고서.hwpx'
WORK = os.path.dirname(os.path.abspath(OUT)) or '.'


def build(h_bar=58, h_stack=52, rh=7.5, ls=160):
    bar_png, stack_png = os.path.join(WORK, '_fig_bar.png'), os.path.join(WORK, '_fig_stack.png')
    chart_bars(bar_png, 150, h_bar, [('체육대회', 74.7, 65), ('학예회', 52.9, 46), ('찾아오는 체험학습', 41.4, 36),
                                     ('어울림의 날', 28.7, 25), ('방학 캠프', 16.1, 14)])
    chart_stacked(stack_png, 170, h_stack, [
        ('행사 주기', [('학생(87명)', [('매년', 63, 1), ('격년', 24, 0)]),
                     ('학부모(40명)', [('매년', 34, 1), ('격년', 6, 0)]),
                     ('교사(20명)', [('매년', 0, 1), ('격년', 20, 0)])]),
        ('상담 방식', [('학부모(40명)', [('상담주간', 25, 1), ('주간+수시', 7, 0.5), ('수시', 8, 0)]),
                     ('교사(20명)', [('상담주간', 2, 1), ('주간+수시', 2, 0.5), ('수시', 16, 0)])]),
    ], ['변경안(매년 / 상담주간)', '절충안', '현행안'])

    b = Builder(ls=ls, rh=rh)
    b.title(['2026학년도 학교교육과정 운영 만족도', '설문 결과 보고(예시)'], '2026. 12. 3.(목)  ○○초등학교')
    b.summary(['교육공동체 147명 응답, 운영 긍정률은 교사 95.0%·학생 80.6%·학부모 62.5%로 대상 간 차이가 있음',
               'AI·디지털 교육 확대는 세 대상 공통 요구로, 2027학년도 학교자율시간 반영을 고려해볼만 함',
               '행사 주기와 상담 방식은 대상별 의견이 달라 교육과정위원회 협의 필요'])

    b.chapter('Ⅰ', '개 요')
    b.box('2026학년도 학교교육과정 운영 결과를 평가하고 2027학년도 편성에 반영', '목 적:')
    b.box('2026. 11. 19.(목) ~ 11. 26.(목)', '기 간:')
    b.box('설문 종류에 따라 대상을 나누어 실시', '대 상:')
    b.cir('만족도 조사: 학생 5·6학년, 학부모, 교사')
    b.cir('교육과정 설계 설문: 학생 3~5학년, 학부모 1~5학년, 교사 전원')
    b.box('온라인 설문 6종(대상 3개 × 설문 2종)', '방 법:')
    b.note('긍정률은 ‘매우 그렇다’와 ‘대체로 그렇다’를 합한 비율(유효 응답 기준)')

    b.chapter('Ⅱ', '응답 현황')
    b.box('설문 6종 총 147건 응답', keep=True)
    b.caption('표', '설문별 응답 현황', '명')
    rows = [['학생', '① 만족도', '5·6학년', '40'], ['학생', '② 설계', '3~5학년', '47'],
            ['학부모', '① 만족도', '1~6학년', '20'], ['학부모', '② 설계', '1~5학년', '20'],
            ['교사', '① 만족도', '전원', '10'], ['교사', '② 설계', '전원', '10'], ['계', '', '', '147']]
    b.table(['대상', '설문', '참여 범위', '응답'], rows, [30, 50, 60, 30],
            align=['CENTER', 'CENTER', 'LEFT', 'CENTER'], bold_rows=(6,),
            shade=lambda r, c, v: '#F2F2F2' if r == 6 else None)

    b.chapter('Ⅲ', '설문 결과')
    b.box('학생이 꼽은 가장 좋았던 행사는 체육대회(74.7%)', keep=True)
    b.caption('그림', '학생이 꼽은 가장 좋았던 행사', '%, 복수 선택')
    b.figure(bar_png, 150, h_bar)
    b.source('교육과정 설계 설문 학생 응답(3~5학년 87명, 예시 자료)')
    b.box('의견이 갈린 쟁점')
    b.cir('행사 주기는 학생·학부모가 매년 운영, 교사는 격년 운영을 선호함')
    b.cir('학부모상담은 학부모가 상담주간, 교사는 수시상담(현행)을 선호함')
    b.dash('교사 업무 부담 경감 방안과 함께 교육과정위원회에서 결정 필요')
    b.caption('그림', '쟁점별 대상 의견 비교', '%')
    b.figure(stack_png, 170, h_stack)
    b.source('교육과정 설계 설문 응답(무응답 제외, 예시 자료)')
    b.box('교육과정 편성 선호', keep=True)
    b.caption('표', '학교자율시간 희망 내용', '%, 복수 선택')
    data = [('AI·디지털 연계', 40.2, 55.0, 75.0), ('독서', 31.0, 70.0, 45.0), ('문화예술', 28.7, 30.0, 20.0)]
    b.table(['항목', '학생', '학부모', '교사'], [[a, f'{x:.1f}', f'{y:.1f}', f'{z:.1f}'] for a, x, y, z in data],
            [70, 33, 33, 34], align=['LEFT', 'CENTER', 'CENTER', 'CENTER'],
            shade=lambda r, c, v: heat(float(v)) if c else None, bold_cells={(0, 1), (1, 2), (0, 3)})
    b.note('굵은 글씨는 대상별 1순위, 색이 진할수록 선택 비율이 높음')

    b.chapter('Ⅳ', '2027학년도 반영 계획')
    b.box('결과가 분명한 영역은 반영하고, 의견이 갈린 영역은 교육과정위원회 협의 후 확정')
    b.cir('AI·디지털 교육을 학교자율시간 운영 내용에 반영하는 방안 검토')
    b.cir('학부모 대상 교육활동 안내·공유 방식 보완을 고려해볼만 함')
    return b, (bar_png, stack_png)


if __name__ == '__main__':
    b, pngs = build()
    pages, gaps = analyze(b, verbose=True)
    rep = b.d.save(OUT)
    for p in pngs:
        os.remove(p)
    print(f'저장: {OUT} (추정 {pages}쪽)')
