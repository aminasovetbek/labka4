from datetime import datetime, timedelta, timezone

def parse_time(s):
    date_part, time_part, tz_part = s.split()
    
    dt = datetime.strptime(date_part + " " + time_part, "%Y-%m-%d %H:%M:%S")
    
    sign = 1 if tz_part[3] == '+' else -1
    h, m = map(int, tz_part[4:].split(':'))
    offset = timedelta(hours=h, minutes=m) * sign
    
    return dt.replace(tzinfo=timezone(offset))

start = parse_time(input().strip())
end = parse_time(input().strip())

start_utc = start.astimezone(timezone.utc)
end_utc = end.astimezone(timezone.utc)

delta = int((end_utc - start_utc).total_seconds())

print(delta)