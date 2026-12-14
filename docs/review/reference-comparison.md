# 참고 자료 및 제출 구조 비교

각 참고 저장소의 GitHub 기본 브랜치와 로컬 복사본의 HEAD가 일치함을 확인했다. 파일 구성의 비교이며 타인의 기능 전체를 검증한 것은 아니다.

| 구분 | 주요 구성 | 자체 작업과 차이 |
|---|---|---|
| 이상원 | `sql`, `evidence`, `tests`, `scripts`, `docs`, 패키지 설정과 Makefile | 여러 DB를 다루는 SQL과 결과 디렉터리가 있다. 자체 작업은 명세에서 허용한 SQLite 한 종류에 집중했다. |
| 백예진 | `sql`, `results`, `docs`, README | SQL과 실행 결과를 별도 폴더로 분리했다. 자체 작업도 SQL 3개와 쿼리별 실제 결과를 분리했다. |
| 자체 | `submission`의 SQL·결과·검증, `review`의 학습 자료, Codex 훅 | SQLite 결과를 텍스트로 남기고 자동 검증을 제공한다. 별도 GitHub 원격 저장소는 아직 생성하지 않았으며 명세는 원격 제출을 요구하지 않는다. |

참고 GitHub 저장소: [이상원](https://github.com/shannonlee-dev/community-workshop-sql-lab), [백예진](https://github.com/bllancck/B6-1.sql-db-design).
