# 교무실 Claude 스킬

초등학교 교무부장이 Claude와 학교 일을 하며 다듬은 스킬 모음입니다.
한글 문서(HWP·HWPX)를 **한글 프로그램 없이** 읽고, 바꾸고, 새로 만드는 일을 중심으로 묶었습니다.

> 스킬(Skill)은 Claude에게 "이 일은 이렇게 하라"고 알려 주는 작업 설명서입니다.
> 한 번 넣어 두면 비슷한 일을 시킬 때 Claude가 알아서 꺼내 읽고 같은 품질로 해냅니다.

## 왜 만들었나

최근 열흘 동안 Claude에게 맡긴 학교 일 18건 가운데 9건이 한글 파일이었습니다.
학급 명렬표, 2학년 학습지, 학교운영위원회 안건, 초빙교사 결과보고서, 가정통신문 서식 맞추기,
부서별 평가 묶기, 설문 결과보고서, 6학년 학습지, 연구학교 신청 서식.

그리고 대화마다 같은 일이 처음부터 되풀이됐습니다. HWP를 HWPX로 바꾸는 변환기를 매번 새로 빌드했고,
글을 바꾸면 글자가 겹치는 줄 배치 캐시 문제를 매번 다시 찾았고, 쪽 수를 맞추느라 매번 계산했습니다.
그 시행착오를 한곳에 모았습니다. 이제 Claude는 같은 실수를 반복하지 않고 바로 일을 시작합니다.

## 스킬 목록

| 스킬 | 하는 일 | 이럴 때 |
|---|---|---|
| [hwp-toolkit](skills/hwp-toolkit/SKILL.md) | HWP·HWPX 읽기(표 안 글 포함), HWP→HWPX 변환, 다시 묶기, 보내기 전 검증 | 한글 파일이 들어오는 모든 일의 바탕 |
| [hwpx-master](skills/hwpx-master/SKILL.md) | 공문·기안문·계획서 양식(HWPX)에 주제에 맞는 본문을 채움. 분량·문체·중점을 먼저 묻고 시작 | "이 양식으로 ○○ 계획서 5쪽 써 줘" |
| [hwpx-report-builder](skills/hwpx-report-builder/SKILL.md) | 양식 없이 공문서 모양 결과보고서를 새로 만듦(□○-※ 번호체계, 표, 인쇄용 그래프, 쪽 맞춤) | 설문 결과보고서, 교육과정 평가 보고서 |
| [ai-literacy-worksheet](skills/ai-literacy-worksheet/SKILL.md) | 교과서 사진으로 초등 과학 AI 리터러시 학습지(HWPX, 정확히 2쪽)를 만듦 | "6학년 과학 ○단원 ○차시 학습지" |
| [school-curriculum-hours](skills/school-curriculum-hours/SKILL.md) | 스쿨마스터 시수 편차를 진단하고 학교 원칙(동시 하교, 연장 금지 등)을 지키며 0으로 맞춤 | 학사일정·단축수업·편제표 조정 |
| [video-meeting-minutes](skills/video-meeting-minutes/SKILL.md) | 회의 녹화 영상을 '한눈에 보기 + 주제별 대화' 회의록 PDF로 정리 | 협의회·전학공·연수 녹화 정리 |
| [booth-showreel-video](skills/booth-showreel-video/SKILL.md) | 수업 자료로 박람회 부스용 3~4분 모션그래픽 영상(배경음악 포함)을 만듦 | 수업 나눔 부스, 행사 상영 영상 |

## 설치

### Claude 앱(claude.ai·데스크톱)

1. [Releases](../../releases) 또는 `dist/` 폴더에서 원하는 스킬의 `.zip` 파일을 받습니다.
2. Claude의 스킬 설정 화면에서 파일을 업로드합니다. (조직 계정은 관리자가 스킬 사용을 켜 두어야 합니다.)
3. 한글 파일을 다루는 스킬은 `hwp-toolkit`을 함께 넣어 주세요.

### Claude Code

```bash
/plugin marketplace add tigerjk9/teacher-claude-skills
/plugin install teacher-claude-skills@teacher-claude-skills
```

또는 저장소를 받아 `skills/` 아래 폴더를 `~/.claude/skills/`에 복사해도 됩니다.

## 이렇게 말하면 됩니다

- "첨부한 가정통신문 서식에 이 내용을 넣어서 다시 만들어 줘" → hwp-toolkit
- "이 hwp 다섯 개를 한 파일로 묶고 서식을 통일해 줘" → hwp-toolkit
- "이 기안문 양식으로 2027 디지털 교육 추진계획 3쪽, 개조식으로" → hwpx-master
- "이 설문 응답 시트로 공문서 양식 결과보고서 만들어 줘" → hwpx-report-builder
- "(교과서 사진) 이 차시로 AI 리터러시 학습지 만들어 줘" → ai-literacy-worksheet
- "(스쿨마스터 캡처) 5학년 2학기 편차가 -3이야, 원칙 지키면서 맞춰 줘" → school-curriculum-hours

## 알아 둘 점

- **한글 프로그램으로 직접 열어 보지는 못합니다.** 쪽 수와 줄바꿈은 계산으로 추정하므로, 받은 파일은 한글에서 한 번 열어 확인해 주세요. 스킬은 그 사실과 추정 쪽 수를 항상 함께 알려 줍니다.
- **개인정보.** 학생 이름·연락처가 든 파일을 다룰 때는 소속 기관의 생성형 AI 사용 지침을 먼저 확인하세요. 스킬은 결과물에 개인을 특정할 수 있는 내용을 싣지 않도록 되어 있습니다.
- 일부 값(요일별 기준 시수, 학습지 양식의 행 높이 등)은 만든 학교에 맞춘 것입니다. 스킬이 처음에 확인하고 여러분 학교 값으로 바꿔 씁니다.

## 함께 쓴 도구

- [neolord0/hwplib · hwpxlib · hwp2hwpx](https://github.com/neolord0) (Apache-2.0): HWP→HWPX 변환. 저장소에 포함하지 않고 처음 실행할 때 받아서 빌드합니다.
- [python-hwpx](https://pypi.org/project/python-hwpx/): HWPX 새 문서 만들기와 쪽 수 추정
- [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) Whisper turbo: 회의 영상 음성 인식
- [Pretendard](https://github.com/orioncactus/pretendard): 영상·회의록 글꼴

## 만든 사람

닷커넥터(Dot_connector, 김진관) · 초등 과학교과전담 · 교무부장
블로그: [닷커넥터의 지식과 경험의 발자국](https://tigerjk9.github.io)

고칠 점이나 여러분 학교에서 써 본 이야기는 [Issues](../../issues)에 남겨 주세요.

## 라이선스

[MIT](LICENSE)
