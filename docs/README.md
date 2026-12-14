# 공연 예약 데이터베이스

SQLite로 공연자, 공연장, 공연, 예약을 관리한다. 공연자는 여러 공연을 하고, 공연장은 여러 공연을 열며, 공연에는 여러 예약이 연결된다. 이름은 TEXT, 식별자·수용 인원·가격·좌석 수는 INTEGER, 날짜는 DATE로 정의했다. SQLite의 DATE는 저장 형식이 강제되는 날짜 타입이 아니므로 `YYYY-MM-DD` 형식으로 입력한다.

## 실행

저장소 루트에서 `cd submission`으로 이동해 `sqlite3 concert.db`를 실행한 후 `.read schema.sql`, `.read data.sql`, `.read queries.sql` 순서로 실행한다. SQLite는 연결마다 외래키를 활성화해야 하므로 schema.sql의 PRAGMA를 같은 연결에서 실행한다. 별도 연결에서는 `PRAGMA foreign_keys=ON;`을 실행한다. 쿼리는 UPDATE와 DELETE를 포함하므로 재실행할 때는 새 DB를 사용한다.

저장소 루트에서 `python3 tests/verify.py`를 실행하면 메모리 DB에서 세 파일을 순서대로 실행하고 실제 결과를 `docs/results/query-results.txt`에 기록한다. `sh tests/completion-check.sh`는 자동 검증 후 수동 평가가 미확인이므로 비영(非零) 종료한다. 테스트 실패 감지는 `python3 tests/verify.py --self-test-failure`로 확인한다.
