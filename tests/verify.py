"""SQLite에서 제출 SQL을 실행하고 결과와 필수 조건을 검증한다."""
from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[1] / 'submission'
connection = sqlite3.connect(':memory:')
connection.executescript((ROOT / 'schema.sql').read_text())
connection.executescript((ROOT / 'data.sql').read_text())
tables = ['performer', 'venue', 'event', 'reservation']
for table in tables:
    assert connection.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0] >= 10
    assert any(column[5] for column in connection.execute(f'PRAGMA table_info({table})'))
assert connection.execute('PRAGMA foreign_keys').fetchone()[0] == 1
assert len(connection.execute('PRAGMA foreign_key_list(event)').fetchall()) >= 2
try:
    connection.execute("INSERT INTO reservation VALUES (999,999,'검증',1,'확정')")
except sqlite3.IntegrityError as error:
    assert 'FOREIGN KEY' in str(error)
else:
    raise AssertionError('존재하지 않는 외래키가 허용됨')

source = (ROOT / 'queries.sql').read_text()
statements = [part.strip() for part in source.split(';') if part.strip()]
assert len(statements) == 15
expected = [3, 3, 2, 10, 10, 10, 11, 11, 10, 9, 5, 5]
output = ['SQLite version: ' + sqlite3.sqlite_version, '초기 테이블 행 수: ' + str({table: connection.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0] for table in tables}), '외래키: 존재하지 않는 이벤트 참조 거부 확인', '']
for index, statement in enumerate(statements, 1):
    cursor = connection.execute(statement)
    output.append(f'### 쿼리 {index:02d}')
    output.append(statement + ';')
    if index <= 12:
        rows = cursor.fetchall()
        assert len(rows) == expected[index - 1], (index, rows)
        output.append('열: ' + ', '.join(column[0] for column in cursor.description))
        output.extend(str(row) for row in rows)
        if index == 7:
            assert ('강', None) in rows
        if index == 9:
            assert ('달빛', 2) in rows
        if index == 10:
            assert (1, 3) in rows
    elif index == 13:
        assert cursor.rowcount == 1
        assert connection.execute('SELECT status FROM reservation WHERE id=4').fetchone() == ('보관',)
        output.append('변경 행 수: 1; 변경 후 상태: 보관')
    elif index == 14:
        assert cursor.rowcount == 1
        assert connection.execute('SELECT COUNT(*) FROM reservation WHERE id=4').fetchone()[0] == 0
        output.append('삭제 행 수: 1; 삭제 후 해당 행 수: 0')
    else:
        assert any(row[1] == 'idx_reservation_event' for row in connection.execute('PRAGMA index_list(reservation)'))
        output.append('생성된 인덱스: idx_reservation_event')
    output.append('')
assert connection.execute('PRAGMA foreign_key_check').fetchall() == []
result = '\n'.join(output)
if '--self-test-failure' in sys.argv:
    raise AssertionError('완료 점검 실패 감지 확인')
(ROOT.parent / 'docs' / 'results' / 'query-results.txt').write_text(result)
print('자동 검증 통과: 스키마, 행 수, 외래키, 쿼리 15개 및 결과')
