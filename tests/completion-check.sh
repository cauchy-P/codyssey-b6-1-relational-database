#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 verify.py
printf '%s\n' '수동 평가 미확인: 학습자의 설명 능력 확인 전이므로 전체 완료 불가.' >&2
exit 1
