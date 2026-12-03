---
name: "video-meeting-minutes"
description: "회의·모임·패널 토론 녹화 영상(mp4 등)을 올리면 공유 목적에 맞춘 관점으로 '한눈에 보기 + 주제별 대화' 회의록 PDF를 만든다. 외국어 영상은 원문과 한국어를 함께 싣는다. 영상 회의록, 모임 기록, 녹화 정리, 회의 영상 요약 요청에 사용."
---

# 영상 → 회의록

회의나 모임 녹화 영상을 받아, 참석하지 못한 사람도 10분 안에 흐름과 결론을 파악하고 필요한 대목은 발언 단위로 찾아 읽을 수 있는 회의록을 만든다. 결과물은 A4 PDF와 같은 내용의 HTML 한 벌이다.

회의록의 가치는 정확성에 있다. 말하지 않은 것을 쓰지 않고, 누가 말했는지 확신이 없으면 지어내지 않는다. 이 원칙이 아래 모든 단계보다 우선한다.

그다음으로 중요한 것은 관점이다. 같은 영상도 왜 정리하고 누구와 나누는지에 따라 무엇을 앞에 둘지, 무엇을 뺄지, 얼마나 길게 쓸지가 달라진다. 도구나 방법보다 사용자가 말한 이유와 관점이 문서의 구성을 정한다. 이 스킬의 형식은 실제 사용자가 결과를 보며 한 줄씩 고쳐 가며 다듬은 것이라, 첫 결과물도 초안으로 내고 짧은 수정 요청을 받아 고치는 것을 전제로 한다.

## 1. 받은 자료 확인

- 필수: 녹화 영상(또는 음성 파일).
- 있으면 훨씬 좋아지는 것: 자동 회의록·전사(Gemini 회의록, 클로바노트 등), 채팅 내보내기, 참석자 명단, 회의 시작 시각, 모임 이름과 회차.
- 발언자 이름이 달린 전사가 함께 왔다면 그것을 뼈대로 삼고 영상은 확인·캡처용으로 쓴다. 시각이 달린 전사가 있으면 3단계 음성 인식은 건너뛴다.

- 사용자가 앞서 만든 회의록 PDF를 본보기로 주면("그것도 이렇게 정리해보자") 그 문서의 구성, 제목 꼴, 문체, 디자인을 이 스킬의 기본 형식보다 우선해 따른다.

### 관점 정하기

작업을 시작하면서 한 번, 이 정리를 왜 하는지와 누구와 나눌지를 묻는다. 사용자가 이미 말했으면 묻지 않는다. 답이 문서의 뼈대를 정하므로 아래 갈래 가운데 어디에 가까운지 판단해 둔다.

| 사용자가 하는 말 | 문서의 성격 |
|---|---|
| 참석 못 한 사람과 나누고 싶다, 기록으로 남기고 싶다 | **전체 흐름**(기본). 주제별로 묶고 결정과 할 일을 분명히 |
| 다른 사람들이 뭐라 했는지 놓쳤다, 내가 한 말도 궁금하다 | **복기**. 발언을 넉넉히 싣고, 사용자 본인의 발언도 빠짐없이 |
| 답보다 어떤 질문이 오갔는지가 궁금하다 | **질문 중심**. 오간 질문을 문서 앞에 모으고, 답은 짧게 이어 붙이거나 2부로 |
| 결정된 것만 알면 된다 | **결정·할 일 중심**. 1부와 '함께 정한 것'을 키우고 2부는 줄이거나 뺀다 |

사용자가 자기를 드러내려는 게 아니라 함께 보자는 뜻을 밝히면, 사용자 본인의 발언 비중을 다른 참석자보다 늘리지 않는다. 너무 길다는 반응은 관점에 맞지 않는 내용이 들어갔다는 신호이니 덜어 낸다.

그 밖에 알 수 없는 것(시작 시각, 화면에 이름이 안 보이는 참석자, 모임 이름·회차)은 영상을 직접 살펴본 뒤(2단계) 한 번에 모아 묻는다. 사용자가 자리에 없으면 '전체 흐름'으로 두고 합리적으로 가정해, 문서 끝이 아니라 전달 메시지에 가정한 내용을 적는다.

## 2. 영상 훑어보기

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO"
# 30초마다 한 장씩, 시각을 찍어 16장짜리 시트로 묶는다
ffmpeg -loglevel error -i "$VIDEO" -vf "fps=1/30,scale=480:-1,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.7,tile=4x4" -q:v 4 work/sheet_%03d.jpg
```

시트를 Read로 보면서 다음을 파악한다: 참석자 타일과 이름표, 화면 공유가 시작되고 바뀌는 지점, 화면에 시계나 날짜가 보이는지. 시트는 작아서 글자가 안 읽히므로, 이름표나 화면 내용을 읽어야 할 때는 그 시각의 원본 프레임을 따로 뽑는다.

```bash
ffmpeg -loglevel error -ss 00:12:30 -i "$VIDEO" -frames:v 1 -q:v 3 work/f_1230.jpg
```

## 3. 음성 인식

이미 `faster-whisper`나 `whisper`가 설치되어 있고 모델을 받을 수 있는 환경이면 그것을 쓴다(large-v3 계열, 언어 ko, 구간별 시각 포함).

Claude 클라우드 작업 공간에서는 Hugging Face와 OpenAI 모델 서버가 막혀 있다. GitHub 릴리스에 있는 sherpa-onnx용 Whisper turbo 모델은 받을 수 있고, 이 조합으로 동작을 확인했다.

```bash
pip install --break-system-packages -q sherpa-onnx soundfile numpy
mkdir -p asr/models asr/scripts && cd asr/models
B=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
curl -sL -o silero_vad.onnx $B/silero_vad.onnx
# 564MB. 중간에 끊기면 같은 명령을 다시 돌려 이어받는다(-C -). 크기가 563790207바이트인지 확인.
curl -sL -C - -o turbo.tar.bz2 $B/sherpa-onnx-whisper-turbo.tar.bz2 && tar xjf turbo.tar.bz2 && rm turbo.tar.bz2
```

`asr/scripts/transcribe.py`로 저장:

```python
#!/usr/bin/env python3
"""영상/음성 -> 시각이 붙은 전사(JSON + TXT). 사용: transcribe.py <입력> <출력폴더> [언어=ko]"""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np, sherpa_onnx, soundfile as sf

src, out = Path(sys.argv[1]), Path(sys.argv[2])
lang = sys.argv[3] if len(sys.argv) > 3 else "ko"
models = Path(__file__).resolve().parent.parent / "models"
out.mkdir(parents=True, exist_ok=True)
wav = out / "audio.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vn",
                "-ac", "1", "-ar", "16000", str(wav)], check=True)

w = models / "sherpa-onnx-whisper-turbo"
rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=str(w / "turbo-encoder.int8.onnx"), decoder=str(w / "turbo-decoder.int8.onnx"),
    tokens=str(w / "turbo-tokens.txt"), language=lang, task="transcribe",
    num_threads=min(4, os.cpu_count() or 2))
vc = sherpa_onnx.VadModelConfig()
vc.silero_vad.model = str(models / "silero_vad.onnx")
vc.silero_vad.min_silence_duration = 0.4
vc.silero_vad.max_speech_duration = 25  # Whisper는 30초까지만 듣는다
vc.sample_rate = 16000
vad = sherpa_onnx.VoiceActivityDetector(vc, buffer_size_in_seconds=120)

audio, sr = sf.read(str(wav), dtype="float32")
total, win, segs, t0 = len(audio) / sr, vc.silero_vad.window_size, [], time.time()

def drain():
    while not vad.empty():
        s = vad.front
        st = rec.create_stream()
        st.accept_waveform(sr, np.array(s.samples, dtype=np.float32))
        rec.decode_stream(st)
        text = st.result.text.strip()
        if text:
            a = s.start / sr
            segs.append({"start": round(a, 1), "end": round(a + len(s.samples) / sr, 1), "text": text})
            if len(segs) % 50 == 0:
                print(f"{a/60:.0f}/{total/60:.0f}분, 경과 {time.time()-t0:.0f}초", flush=True)
        vad.pop()

for i in range(0, len(audio) - win + 1, win):
    vad.accept_waveform(audio[i:i + win])
    drain()
vad.flush(); drain()

hms = lambda x: f"{int(x)//3600:d}:{int(x)%3600//60:02d}:{int(x)%60:02d}"
(out / "transcript.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1), encoding="utf-8")
(out / "transcript.txt").write_text("\n".join(f"[{hms(s['start'])}] {s['text']}" for s in segs), encoding="utf-8")
print(f"완료: {len(segs)}구간, 영상 {total/60:.1f}분, 처리 {time.time()-t0:.0f}초 -> {out}/transcript.txt")
```

```bash
python3 asr/scripts/transcribe.py "$VIDEO" work/asr ko
```

- 속도는 CPU 2개 기준 영상 길이의 약 1/4이다(90분 영상 ≈ 25분). 10분을 넘길 것 같으면 백그라운드로 돌리고, 그동안 2단계와 캡처 후보 고르기를 진행한다.
- 전사에는 발언자 구분이 없다. 발언자는 4단계에서 붙인다.
- 외국어 회의(국제 패널, 해외 연수 등)는 그 언어로 전사한다(언어 인자 en 등). 여러 언어가 섞였으면 언어별 구간을 나눠 각각 돌린다. 한국어 번역은 전사 원문을 확인한 뒤 Claude가 직접 한다.
- 음성 인식은 고유명사(사람 이름, 서비스 이름, 학교 이름)를 자주 틀린다. 화면 공유에 보이는 글자, 채팅, 사용자가 준 명단으로 바로잡고, 근거 없이 그럴듯한 철자로 바꾸지 않는다.

## 4. 누가 말했는지 정하기

이름은 다음 근거로만 붙인다. 위에 있을수록 믿을 만하다.

1. 발언자 이름이 달린 전사나 자동 회의록
2. 그 시각 프레임의 이름표와 발언자 강조 표시(Meet·Zoom의 테두리, 큰 화면에 뜬 사람), 화면 공유자 표시
3. 음성 내용: 자기소개, 진행자가 이름을 불러 발언을 넘기는 대목, 서로 부르는 호칭
4. 사용자에게 확인

얼굴 생김새만 보고 누구인지 추정하지 않는다. 발언이 길게 이어지는 구간은 시작과 중간 프레임을 한두 장 뽑아 확인하면 충분하다. 끝내 알 수 없는 발언자는 '참석자 A'처럼 두고, 전달할 때 어느 대목인지 알려 확인을 받는다.

## 5. 내용 구성

전사를 처음부터 끝까지 읽고 나서 구성한다. 앞부분만 보고 주제를 정하지 않는다.

- **주제는 시간순이 아니라 내용으로 묶는다.** 5~8개가 적당하다. 회의 처음과 끝에 나뉘어 나온 이야기도 같은 주제면 한 곳에 모으고, 각 발언에 실제 시각을 붙여 순서를 알 수 있게 한다. 주제 순서는 대체로 처음 등장한 순서를 따른다.
- **발언을 고른다.** 인사, 마이크 확인, 맞장구, 반복은 뺀다. 구체적인 사례, 수치, 도구 이름, 질문과 그 답, 의견이 갈린 지점, 결정은 남긴다.
- **시각 표기.** 시작 시각을 알면 '시작 시각 + 녹화 위치'로 계산한 실제 시각(HH:MM)을 쓴다. 모르면 녹화 위치(MM:SS)를 쓰고 '이번 모임은'의 안내 문장도 그에 맞춘다. 화면 캡처 설명에는 항상 녹화 위치를 쓴다.
- **화면 캡처.** 발언자가 화면으로 보여 주며 설명한 것(만든 사이트, 자료, 도구) 가운데 글만으로 전달이 안 되는 것을 고른다. 주제마다 0~3곳, 한 곳에 1~2장. 뽑은 프레임은 반드시 직접 열어 보고 전환 중이거나 가려진 장면이면 몇 초 옮겨 다시 뽑는다. 설명은 '무엇의 어떤 화면인지(녹화 12:30)' 형식.
- **얼굴 사진.** 참석자 타일이 잘 보이는 프레임에서 한 사람씩 정사각형으로 잘라 쓴다(`-vf crop=w:h:x:y`). 사람마다 후보 프레임을 서너 장 뽑아 직접 보고, 눈을 감았거나 입을 크게 벌렸거나 고개를 돌린 장면은 버리고 자연스러운 표정을 고른다. 사용자가 특정 시각의 사진을 바꿔 달라고 하면 그 앞뒤에서 다시 고른다. 카메라를 끈 사람은 사진 없이 이름만 둔다.
- **외국어 발언.** 카드마다 원문을 먼저, 한국어를 바로 아래에 둔다. 화면 캡처가 있는 대목은 '캡처 - 원문 - 한국어' 순서로 놓는다. 원문도 요약하되 한국어와 같은 내용을 담아 서로 대조할 수 있게 한다.

## 6. 문서 구성과 문체

순서와 제목은 아래를 그대로 따른다.

| 부분 | 내용 |
|---|---|
| 머리 | 작은 글씨로 모임 이름과 회차 → 큰 제목 → 일시(요일)·시작~끝·장소 → 주제 / 진행 / 기록 |
| 이번 모임은 | 세 문단. ① 어떤 자리였고 무엇에서 출발했는지 ② 앞부분·가운데·뒷부분으로 본 흐름과 가장 길게 다룬 것 ③ 정리 방식 안내(모든 발언을 옮기지 않았고, 뜻을 살려 줄였으며, 무엇을 바탕으로 정리했고, 시각 기준이 무엇인지) |
| 함께한 사람들 | 표(이름, 역할, 이번에 나눈 것)와 얼굴 사진 줄. 듣기만 한 사람은 '함께 들음'. 불참자나 불참 사유는 적지 않는다. 사람 소개보다 내용이 먼저인 문서(질문 중심, 외부 패널)에서는 이 부분을 문서 맨 끝으로 옮긴다 |
| 1부. 한눈에 보기 | 주제마다 제목(2부로 가는 링크)과 글머리표 1~2개. 끝에 '함께 정한 것과 다음 할 일' 상자. 질문 중심 문서에서는 이 자리에 '오간 질문'을 둔다(질문, 물은 사람 → 받은 사람, 시각) |
| 2부. 주제별 대화 | 주제 띠 제목 아래 발언 카드. 사이사이 화면 캡처 |
| 채팅으로 나눈 링크 | 채팅 기록이나 화면에서 확인한 주소만. 주소, 올린 사람, 무엇인지. 확인된 링크가 없으면 이 부분을 뺀다 |

문체 규칙:

- **큰 제목**은 '핵심 주제: 이 모임의 흐름을 담은 한 문장' 꼴. 주제 이름만 반복하지 말고 이야기가 어디서 시작해 어디에 닿았는지를 담는다. '세계 교사들', '혁신' 같은 거창한 말은 피하고 실제로 오간 이야기의 크기에 맞춘다. 파일 이름도 같은 기준으로 '날짜_모임이름_주제' 정도로 담백하게 짓는다.
- **1부 글머리표**는 '~다'로 끝나는 평서문 한두 문장에 핵심 주장과 구체적 근거를 담고, 끝에 (이름 HH:MM)을 붙인다. 답이 나지 않은 질문은 질문 그대로 둔다.
- **함께 정한 것과 다음 할 일**은 '**합의**: …'를 먼저, 이어서 '**이름**: 할 일'. 실제로 합의하거나 맡겠다고 말한 것만 쓴다. 결정된 것이 없으면 '정한 것 없음, 다음에 이어서 논의'라고 쓴다.
- **2부 발언 카드**는 말한 사람의 1인칭 목소리와 말투(합쇼체·해요체)를 살려 2~6문장, 길면 두 문단으로 줄인다. 말한 내용의 구체성(숫자, 이름, 예시)은 지키고 군말은 뺀다. 모든 카드에 '요약' 표시를 달아 그대로 옮긴 말이 아님을 밝힌다.
- 다른 사람에게 던진 **질문** 카드는 옅은 바탕(`turn q`)으로 표시한다.
- 꾸밈용 이모지, 과장된 평가, 회의에 없던 해석이나 제안을 넣지 않는다.

## 7. HTML 작성과 PDF 변환

아래 틀을 `work/doc/minutes.html`로 쓰고 이미지를 같은 폴더에 둔다. 발언자마다 `c1`~`c7` 색을 하나씩 정해 문서 전체에서 같은 색을 쓴다.

```html
<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<title>{모임 이름과 회차} 주요 내용</title>
<style>
@page { size: A4; margin: 15mm 13mm; }
* { box-sizing: border-box; }
body { font-family: Pretendard, "Noto Sans KR", "Noto Sans CJK KR", "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
  font-size: 10.5pt; line-height: 1.7; color: #222; margin: 0 auto; max-width: 184mm; word-break: keep-all;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
a { color: #2b5c8a; text-decoration: none; }
.kicker { color: #2b5c8a; font-size: 10.5pt; margin: 0; }
h1 { font-size: 22pt; line-height: 1.3; margin: 4px 0 8px; }
.meta { color: #777; font-size: 10pt; margin: 0; line-height: 1.6; }
.rule { border: 0; border-top: 2.5px solid #222; margin: 12px 0 20px; }
h2 { font-size: 15pt; margin: 26px 0 12px; padding-bottom: 6px; border-bottom: 2px solid #222; break-after: avoid; }
.note { color: #777; font-size: 9pt; margin: -4px 0 12px; }
.lead { background: #efede8; border-radius: 6px; padding: 14px 18px; }
.lead h3 { margin: 0 0 4px; font-size: 12pt; }
.lead p { margin: 0 0 8px; } .lead p:last-child { margin: 0; }
table.people { width: 100%; border-collapse: collapse; font-size: 10pt; }
table.people th, table.people td { border: 1.5px solid #dcd8cc; padding: 5px 10px; }
table.people th { background: #f3f1ec; }
table.people td:nth-child(1), table.people td:nth-child(2) { text-align: center; white-space: nowrap; }
.faces { display: grid; grid-template-columns: repeat(6, 1fr); gap: 10px; margin-top: 12px; }
.faces figure { margin: 0; text-align: center; color: #777; font-size: 9.5pt; }
.faces img { width: 100%; aspect-ratio: 1; object-fit: cover; border-radius: 6px; display: block; }
.glance h3 { font-size: 11.5pt; margin: 14px 0 2px; break-after: avoid; }
.glance h3 a { color: #222; }
.glance ul, .decisions ul, .links ul { margin: 0; padding-left: 20px; }
.decisions { border: 1.5px solid #2b5c8a; border-radius: 6px; padding: 12px 18px; margin-top: 20px; break-inside: avoid; }
.decisions h3 { color: #2b5c8a; margin: 0 0 4px; font-size: 11.5pt; }
.topic { font-size: 13pt; background: #efede8; border-left: 5px solid #2b5c8a; padding: 5px 12px; margin: 24px 0 0; break-after: avoid; }
.turn { border-top: 2px solid #dcd8cc; padding: 6px 10px 10px 0; break-inside: avoid; }
.turn.q { background: #f3efe4; margin: 0 -10px; padding-left: 10px; padding-right: 10px; }
.turn header { display: flex; align-items: center; gap: 10px; margin-bottom: 2px; }
.turn .name { font-weight: 700; font-size: 11pt; }
.turn time { color: #777; font-size: 10pt; }
.turn .badge { font-size: 8pt; color: #777; border: 1px solid #cfcabd; border-radius: 3px; padding: 0 4px; background: #fff; line-height: 1.5; }
.turn .body { display: grid; grid-template-columns: 22mm 1fr; gap: 12px; }
.turn .body img { width: 22mm; height: 22mm; object-fit: cover; border-radius: 5px; }
.turn .body.noimg { grid-template-columns: 1fr; }
.turn .orig { color: #555; font-size: 9.8pt; margin-bottom: 2px; }
.turn .orig + p { margin-bottom: 8px; }
.turn.long { break-inside: auto; }
.newpart { break-before: page; }
.turn p { margin: 0 0 5px; }
.c1 { color: #2b5c8a; } .c2 { color: #8a5a2b; } .c3 { color: #8a2b6b; } .c4 { color: #2e6b4a; } .c5 { color: #a03a2e; } .c6 { color: #4a4a7a; } .c7 { color: #555; }
.shots { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 10px 0 12px; break-inside: avoid; }
.shots.one { grid-template-columns: 1fr; padding: 0 11%; }
.shots img { width: 100%; border-radius: 5px; border: 1px solid #dcd8cc; display: block; }
.shots figcaption { grid-column: 1 / -1; text-align: center; color: #777; font-size: 9pt; }
.links li span { color: #777; font-size: 9.5pt; }
</style></head><body>

<p class="kicker">{모임 이름과 회차}</p>
<h1>{핵심 주제: 흐름을 담은 한 문장}</h1>
<p class="meta">{2026. 1. 2.(금) 19:00~20:30, 장소}<br>주제: {…} / 진행: {이름(역할)} / 기록: {이름}</p>
<hr class="rule">

<div class="lead"><h3>이번 모임은</h3>
<p>{어떤 자리였고 무엇에서 출발했는지}</p>
<p>{앞부분 … 가운데 … 뒷부분 …}</p>
<p>{정리 방식과 시각 기준 안내}</p></div>

<h2>함께한 사람들</h2>
<table class="people"><tr><th>이름</th><th>역할</th><th>이번에 나눈 것</th></tr>
<tr><td>{이름}</td><td>{역할}</td><td>{나눈 것}</td></tr></table>
<div class="faces"><figure><img src="face_1.jpg">{이름}</figure></div>

<h2>1부. 한눈에 보기</h2>
<p class="note">주제 제목을 누르면 2부의 해당 대화로 갑니다. 괄호 안은 말한 사람과 시각입니다.</p>
<div class="glance">
<h3><a href="#t1">1. {주제}</a></h3>
<ul><li>{핵심 한두 문장}. ({이름} {HH:MM})</li></ul>
</div>
<div class="decisions"><h3>함께 정한 것과 다음 할 일</h3>
<ul><li><b>합의</b>: {…}</li><li><b>{이름}</b>: {할 일}</li></ul></div>

<h2>2부. 주제별 대화</h2>
<p class="note">발언은 녹화를 바탕으로 뜻을 살려 줄였습니다. 질문은 옅은 바탕으로 표시했습니다. 화면 캡처 아래 시각은 녹화 영상 위치입니다.</p>

<h3 class="topic" id="t1">1. {주제}</h3>
<section class="turn"><header><span class="name c1">{이름}</span><time>{HH:MM}</time><span class="badge">요약</span></header>
<div class="body"><img src="face_1.jpg"><div><p>{줄인 발언}</p></div></div></section>
<figure class="shots"><img src="shot_1230.jpg"><img src="shot_1330.jpg"><figcaption>{무엇의 어떤 화면}(녹화 12:30, 13:30)</figcaption></figure>
<section class="turn q"><header><span class="name c2">{이름}</span><time>{HH:MM}</time><span class="badge">요약</span></header>
<div class="body"><img src="face_2.jpg"><div><p>{질문}</p></div></div></section>
<!-- 캡처가 한 장이면 <figure class="shots one">, 얼굴 사진이 없으면 <div class="body noimg"> -->
<!-- 외국어 발언: <p class="orig">{원문}</p><p>{한국어}</p> 를 문단마다 짝지어 쓴다 -->
<!-- 여섯 문장이 넘는 긴 카드는 class="turn long"으로 두어 쪽을 넘어 이어지게 한다 -->

<h2>채팅으로 나눈 링크</h2>
<div class="links"><ul><li><a href="https://{주소}">{주소}</a> <span>{이름}, {무엇인지}</span></li></ul></div>
</body></html>
```

참석자가 6명이 아니면 `.faces`의 열 수를 인원에 맞춘다(7명 이상은 두 줄). 사진 용량을 줄이려면 캡처는 가로 1280px, 얼굴은 300px JPEG로 저장한다.

**쪽 나눔.** 내용이 이어지는 곳에서는 쪽 아래에 큰 여백을 남기지 않는다. 카드와 캡처를 통째로 다음 쪽으로 넘기는 `break-inside: avoid`는 짧은 카드에만 쓰고, 긴 카드는 `turn long`으로 쪽을 넘어 이어지게 한다. 캡처 묶음이 넘어가 큰 여백이 생기면 캡처를 앞뒤 카드 사이로 옮기거나 한 장으로 줄인다. 반대로 영역이 아예 바뀌는 곳(2부 시작, 문서 끝의 함께한 사람들)은 여백이 생겨도 `class="newpart"`로 새 쪽에서 시작해도 된다.

```bash
cd work/doc
google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=minutes.pdf "file://$PWD/minutes.html"
pdftoppm -r 60 -png minutes.pdf pg   # 쪽마다 열어 보며 확인
```

Chrome이 없으면 Playwright의 Chromium 등 쓸 수 있는 다른 렌더러를 쓴다. HTML도 함께 전달하므로, 마지막에 `<img src>`를 base64 데이터 URI로 바꾼 단일 파일 사본을 만들어 둔다.

## 8. 점검과 전달

전달 전에 직접 확인한다.

- 쪽 이미지를 열어 본다: 한글이 깨지지 않았는지, 캡처와 설명이 쪽을 넘어가며 갈라지지 않았는지, 빈 쪽이 없는지. 내용이 이어지는데 쪽 아래가 4분의 1 넘게 비어 있으면 7단계의 쪽 나눔 규칙대로 고친다.
- 얼굴 사진을 모아 놓고 한 번 더 본다. 어색한 표정이 있으면 다른 프레임으로 바꾼다.
- 처음에 정한 관점에 맞는지 다시 본다. 관점에서 벗어난 주제나 발언이 분량을 차지하고 있으면 덜어 낸다.
- 1부의 모든 (이름 시각)이 2부의 카드와 맞는지, 1부 주제 링크가 2부 제목과 이어지는지.
- 숫자, 날짜, 고유명사, 링크 주소를 전사와 프레임에서 다시 대조한다.
- 캡처에 학생 얼굴·이름, 성적, 연락처 같은 제3자 개인정보가 보이면 그 장면은 쓰지 않거나 가린다.

PDF와 HTML 파일을 전달하면서 짧게 알린다: 확신이 없는 발언자·고유명사와 그 위치, 가정한 것(시작 시각 등), 음질 때문에 빠진 구간. 참석자 얼굴과 이름이 실린 문서이므로 모임 밖으로 공유할 때는 참석자 동의를 확인하라고 한 줄 덧붙인다. md 파일로는 전달하지 않는다. 읽기 불편하다는 반응이 많았다.

## 9. 수정 요청 받기

첫 결과물은 초안이다. 사용자는 보통 결과를 보고 한 줄씩 짚는다. 요청받은 것만 고치고 나머지는 그대로 두며, 고친 PDF를 다시 전달한다. 자주 나오는 요청과 처리는 다음과 같다.

| 요청 | 처리 |
|---|---|
| "16:32:54 사진 바꿔 줘" | 그 사람의 그 시각 사진만 앞뒤 프레임에서 다시 고른다 |
| "너무 길어" | 관점에 맞지 않는 주제와 발언부터 덜고, 남은 카드는 문장을 줄인다 |
| "질문을 앞에 두고" | 질문 중심 구성으로 바꾼다(1단계 표) |
| "영어 원문도 같이" | 외국어 발언 형식으로 바꾼다(5단계) |
| "이 페이지 아래 여백이 아까워" | 7단계 쪽 나눔 규칙으로 이어 붙인다 |
| "제목이 거창해" | 실제 오간 이야기 크기로 줄인다. 파일 이름도 함께 |
| "사람 소개는 맨 뒤로" | 함께한 사람들을 문서 끝으로 옮기고 새 쪽에서 시작한다 |

한 번 받은 수정 요청이 이 사용자의 취향으로 보이면(예: 함께한 사람들은 늘 맨 뒤) 같은 대화 안의 다음 회의록에도 적용하고, 적용했다고 한 줄 알린다.