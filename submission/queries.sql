-- 01 기본 조회: 서울 공연장을 이름순으로 조회한다.
SELECT name, city FROM venue WHERE city='서울' ORDER BY name;
-- 02 기본 조회: 가격이 높은 공연 3개를 조회한다. SQLite의 LIMIT 문법.
SELECT id, price FROM event ORDER BY price DESC, id LIMIT 3;
-- 03 기본 조회: 재즈 공연자를 조회한다.
SELECT name FROM performer WHERE genre='재즈' ORDER BY name;
-- 04 기본 조회: 확정 예약을 조회한다.
SELECT id, customer_name FROM reservation WHERE status='확정' ORDER BY id;
-- 05 조인: 공연과 공연자 이름을 연결한다.
SELECT event.id, performer.name FROM event INNER JOIN performer ON event.performer_id=performer.id ORDER BY event.id;
-- 06 조인: 공연과 장소를 연결한다.
SELECT event.id, venue.name FROM event INNER JOIN venue ON event.venue_id=venue.id ORDER BY event.id;
-- 07 조인: 공연이 없는 공연자도 포함한다.
SELECT performer.name, event.id FROM performer LEFT JOIN event ON event.performer_id=performer.id ORDER BY performer.id, event.id;
-- 08 조인: 예약별 공연 날짜를 연결한다.
SELECT reservation.id, reservation.customer_name, event.event_date FROM reservation INNER JOIN event ON reservation.event_id=event.id ORDER BY reservation.id;
-- 09 집계: 공연자별 공연 수를 센다.
SELECT performer.name, COUNT(event.id) AS event_count FROM performer LEFT JOIN event ON performer.id=event.performer_id GROUP BY performer.id, performer.name ORDER BY performer.id;
-- 10 집계: 공연별 확정 예약 좌석을 합한다.
SELECT event_id, SUM(seats) AS seats_total FROM reservation WHERE status='확정' GROUP BY event_id ORDER BY event_id;
-- 11 집계: 장르별 공연 가격 평균을 계산한다.
SELECT performer.genre, AVG(event.price) AS average_price FROM performer INNER JOIN event ON performer.id=event.performer_id GROUP BY performer.genre ORDER BY performer.genre;
-- 12 서브쿼리: 평균 가격보다 비싼 공연을 조회한다.
SELECT id, price FROM event WHERE price > (SELECT AVG(price) FROM event) ORDER BY id;
-- 13 수정: 취소된 예약의 상태를 보관으로 바꾼다.
UPDATE reservation SET status='보관' WHERE id=4;
-- 14 삭제: 보관한 예약 1건을 삭제한다.
DELETE FROM reservation WHERE id=4 AND status='보관';
-- 15 인덱스: 예약의 공연별 조회와 조인에 사용하는 열에 인덱스를 만든다.
CREATE INDEX idx_reservation_event ON reservation(event_id);
