# 거래 일정 (KRX·NXT)
프로그램이 하루 한 번 읽는 휴장일·거래시간 변경 일정입니다.

- `calendar.json` — `closed`: 평일 휴장일, `special`: 정규장 시작·마감이 평소(09:00~15:30)와 다른 날. `status`가 `expected`면 공지 전 예상, `official`이면 공지로 확인한 값입니다.
- `check_calendar.py` — 올리기 전 검사.

최종 기준은 한국거래소와 넥스트레이드의 공지입니다.
