from datetime import datetime, timedelta, timezone
import math

def is_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

def parse_datetime(s):
    date_part, tz_part = s.split()
    dt = datetime.strptime(date_part, "%Y-%m-%d")

    sign = 1 if tz_part[3] == '+' else -1
    h, m = map(int, tz_part[4:].split(':'))
    offset = timedelta(hours=h, minutes=m) * sign

    return dt.replace(tzinfo=timezone(offset))

birth = parse_datetime(input().strip())
now = parse_datetime(input().strip())

now_utc = now.astimezone(timezone.utc)

bm, bd = birth.month, birth.day
year = now.year

while True:
    if bm == 2 and bd == 29 and not is_leap(year):
        candidate = datetime(year, 2, 28, tzinfo=birth.tzinfo)
    else:
        candidate = datetime(year, bm, bd, tzinfo=birth.tzinfo)

    candidate_utc = candidate.astimezone(timezone.utc)

    if candidate_utc >= now_utc:
        delta_seconds = (candidate_utc - now_utc).total_seconds()
        if delta_seconds == 0:
            print(0)
        else:
            print(math.ceil(delta_seconds / 86400))
        break

    year += 1