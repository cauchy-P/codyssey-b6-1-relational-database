# B6-1 명세 필수 요구 검증표

기준: `미션 명세.md`의 절 번호. 증거 경로는 이 문서가 있는 `docs/review` 기준이다. 통과는 적힌 범위의 실제 실행 또는 파일 확인을 뜻하며, 학습자의 설명 능력은 별도로 확인한다.

| 명세 위치 | 개별 필수 요구 | 검증 방법·실제 증거 | 상태 |
|---|---|---|---|
| 2.1, 4.2 | 자유 주제의 데이터베이스 1개 | 공연 예약 주제, `../README.md` 및 `../../submission/schema.sql` | 통과 |
| 2.1, 4.2 | 최소 4개 테이블 | SQLite [검증 스크립트](../../tests/verify.py)의 테이블별 조회, `../results/query-results.txt` | 통과 |
| 2.1, 4.2 | FK를 이용한 1:N 관계 최소 2개 | `../../submission/schema.sql`의 event→performer·venue; SQLite `foreign_key_list(event)` 검사 | 통과 |
| 2.2, 4.2 | 각 테이블에 PK 정의 | `../../submission/schema.sql`과 [검증 스크립트](../../tests/verify.py)의 `PRAGMA table_info` 확인 | 통과 |
| 2.2, 4.3 | 스키마에 FK·제약조건 정의 | `../../submission/schema.sql`의 REFERENCES·NOT NULL·UNIQUE 확인 | 통과 |
| 2.2, 4.7 | 스키마 생성 SQL 한 파일 | `../submission/schema.sql`을 SQLite에서 실행 | 통과 |
| 2.3, 4.4 | 샘플 INSERT SQL 한 파일 | `../submission/data.sql`을 스키마 다음에 실행 | 통과 |
| 2.3, 4.4 | 각 테이블 10행 이상 | [검증 스크립트](../../tests/verify.py)의 초기 행 수 확인: 10·10·10·11 | 통과 |
| 4.4 | FK 연결 데이터가 실제 관계를 가짐 | 쿼리 05–08의 조인 결과, `../results/query-results.txt` | 통과 |
| 4.4 | 참조 부모 행을 자식보다 먼저 입력 | `../../submission/data.sql` 순서 performer·venue·event·reservation 및 FK 활성화 상태 실행 | 통과 |
| 2.4, 4.5, 4.7 | 핵심 쿼리 15개 이상을 SQL 한 파일로 제출 | `../../submission/queries.sql`의 01–15, [검증 스크립트](../../tests/verify.py)가 15개 확인·실행 | 통과 |
| 4.5 | 기본 조회 4개 이상 | `../../submission/queries.sql` 01–04와 실행 결과 | 통과 |
| 4.5 | 기본 조회에 WHERE 포함 | 쿼리 01·03·04와 실행 결과 | 통과 |
| 4.5 | 기본 조회에 ORDER BY 포함 | 쿼리 01–04와 실행 결과 | 통과 |
| 4.5 | 기본 조회에 LIMIT 포함 | 쿼리 02와 실행 결과 | 통과 |
| 4.5 | 조인 4개 이상 | 쿼리 05–08과 실행 결과 | 통과 |
| 4.5 | INNER JOIN 2개 이상 | 쿼리 05·06·08과 실행 결과 | 통과 |
| 4.5 | LEFT JOIN 1개 이상 | 쿼리 07과 NULL 결과 | 통과 |
| 4.5 | GROUP BY 집계 3개 이상 | 쿼리 09–11과 실행 결과 | 통과 |
| 4.5 | COUNT·SUM·AVG 중 2개 이상 | 쿼리 09 COUNT, 10 SUM, 11 AVG와 실행 결과 | 통과 |
| 4.5 | 서브쿼리 1개 이상 | 쿼리 12와 실행 결과 | 통과 |
| 4.5 | UPDATE와 DELETE 각 1개 이상 | 쿼리 13·14, [검증 스크립트](../../tests/verify.py)의 영향 행 수와 상태 검사 | 통과 |
| 4.5 | CREATE INDEX 1개 이상과 이유 | 쿼리 15 주석과 인덱스 목록 검사·결과 | 통과 |
| 2.4, 4.6 | 각 쿼리 실행 결과 보존 | `../results/query-results.txt` 01–15별 행·변경 수·인덱스 결과 | 통과 |
| 4.6 | 각 쿼리에 한 줄 설명 | `../../submission/queries.sql`의 01–15 주석 검토 | 통과 |
| 4.7 | 결과 이미지 또는 텍스트 폴더 | `../results/query-results.txt` | 통과 |
| 4.1, 6 | 로컬 실행 가능한 DB 준비 | Python sqlite3 메모리 DB에서 실제 실행, 결과 파일의 SQLite 버전 | 통과 |
| 4.1, 6 | SQL 실행 도구 준비 | 로컬 `sqlite3` CLI로 세 SQL 파일 실행; README 사용법 | 통과 |
| 4.2 | 컬럼 타입을 의미에 맞게 선택 | `../../submission/schema.sql`의 TEXT·INTEGER·DATE와 README의 SQLite 타입 설명 | 통과 |
| 4.2 | 테이블·컬럼 이름에 역할 반영 | `../../submission/schema.sql`의 performer, event_date 등 검토 | 통과 |
| 4.3 | NOT NULL 최소 하나 | `../../submission/schema.sql`의 performer.name 등 선언 확인 | 통과 |
| 4.3 | UNIQUE 최소 하나 | `../../submission/schema.sql`의 performer.name 등 선언 확인 | 통과 |
| 4.3 | 없는 FK 참조가 실제 차단 | SQLite FK 활성 후 존재하지 않는 event 참조 INSERT 거부, [검증 스크립트](../../tests/verify.py)와 결과 파일 | 통과 |
| 7 | 백엔드 프레임워크를 사용하지 않음 | 제출 파일 확인: SQL과 Python 표준 sqlite3 검증 도구만 존재 | 통과 |
| 7 | 로컬 DB만 사용 | [검증 스크립트](../../tests/verify.py)의 SQLite 메모리 연결 및 README의 로컬 파일 DB | 통과 |
| 7 | 뷰·프로시저·트리거 미사용 | 스키마와 쿼리 파일 검토 | 통과 |
| 3 | 학습자가 DB·테이블 분리·PK/FK·1:N을 설명 | `lecture.md`, `peer-review-study.md`로 준비; 실제 구술 확인 전 | 미확인 |
| 3 | 학습자가 SELECT·INSERT·UPDATE·DELETE의 용도 설명 | `../../submission/queries.sql`, `../../submission/data.sql` 기반 자료; 실제 구술 확인 전 | 미확인 |
| 3 | 학습자가 JOIN·GROUP BY의 연결·집계 원리 설명 | `lecture.md` 및 쿼리 05–11; 실제 구술 확인 전 | 미확인 |
| 3 | 학습자가 검색·정렬·집계·랭킹 해결 방식 설명 | 쿼리 01·02·09–12와 학습 자료; 실제 구술 확인 전 | 미확인 |
| 3 | 학습자가 인덱스의 필요성과 적용 컬럼 설명 | 쿼리 15와 `lecture.md`; 실제 구술 확인 전 | 미확인 |

## 권장·선택·보너스 구분

4.1의 표준 SQL 사용은 권장이고, SQLite 고유 문법을 쓴 쿼리에는 해당 주석을 달았다. ERD는 선택이며 만들지 않았다. 5절의 JOIN·서브쿼리 비교, 별도 데이터 정합성 실험, 미니 리포트는 보너스이므로 수행하지 않았다. 없는 FK 참조 차단은 평가 기준이 명시한 필수 검증이어서 수행했다. Codex 훅은 별도 공통 지침이며 신뢰 후 자동 발동은 미확인이다.
