#!/usr/bin/env bash
# HWP(바이너리) -> HWPX 변환. 한글 프로그램 없이 리눅스·맥에서 동작한다.
# 처음 한 번만 neolord0/hwplib·hwpxlib·hwp2hwpx(Apache-2.0) 소스를 받아 javac로 빌드하고 캐시에 둔다.
# Maven Central이 막힌 환경을 고려해 mvn 대신 javac로 직접 컴파일한다.
# 사용: hwp2hwpx.sh 입력.hwp [출력.hwpx]
set -euo pipefail
IN="${1:?사용: hwp2hwpx.sh 입력.hwp [출력.hwpx]}"
OUT="${2:-${IN%.*}.hwpx}"
HERE="$(cd "$(dirname "$0")" && pwd)"
CACHE="${HWP2HWPX_CACHE:-$HOME/.cache/hwp2hwpx}"
CLS="$CACHE/classes"

command -v javac >/dev/null || { echo "javac가 필요합니다(JDK 11 이상)." >&2; exit 1; }

if [ ! -f "$CLS/Convert.class" ]; then
  echo "[hwp2hwpx] 처음 실행: 변환 라이브러리를 빌드합니다(1~2분)." >&2
  mkdir -p "$CACHE/src" "$CLS"
  for r in hwplib hwpxlib hwp2hwpx; do
    [ -d "$CACHE/src/$r" ] || git clone -q --depth 1 "https://github.com/neolord0/$r.git" "$CACHE/src/$r"
  done
  # JDK 11+에는 javax.xml.bind가 없으므로 표준 Base64로 바꿔 준다.
  sed -i.bak 's/^import javax.xml.bind.DatatypeConverter;//; s/DatatypeConverter.parseBase64Binary(\(.*\));/java.util.Base64.getMimeDecoder().decode(\1);/' \
    "$CACHE/src/hwplib/src/main/java/kr/dogfoot/hwplib/reader/HWPReader.java"
  find "$CACHE/src/hwplib/src/main/java" "$CACHE/src/hwpxlib/src/main/java" \
       "$CACHE/src/hwp2hwpx/src/main/java" -name '*.java' > "$CACHE/srcs.txt"
  echo "$HERE/Convert.java" >> "$CACHE/srcs.txt"
  javac -nowarn -encoding UTF-8 -d "$CLS" @"$CACHE/srcs.txt" 2>&1 | grep -v -E '^Note|Picked up' || true
  for r in hwplib hwpxlib hwp2hwpx; do
    if [ -d "$CACHE/src/$r/src/main/resources" ]; then cp -r "$CACHE/src/$r/src/main/resources/." "$CLS/"; fi
  done
  [ -f "$CLS/Convert.class" ] || { echo "[hwp2hwpx] 빌드 실패" >&2; exit 1; }
fi

java -cp "$CLS" Convert "$IN" "$OUT" 2>&1 | grep -v 'Picked up' || true
[ -s "$OUT" ] || { echo "[hwp2hwpx] 변환 실패: $OUT 이 만들어지지 않음" >&2; exit 1; }
