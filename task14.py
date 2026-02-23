from datetime import datetime, timedelta

def to_utc(line):
    date_part, utc_part = line.split()
    dt = datetime.strptime(date_part, "%Y-%m-%d")
    
    sign = 1 if utc_part[3] == '+' else -1
    h, m = map(int, utc_part[4:].split(":"))
    offset = timedelta(hours=h, minutes=m)
    
    return dt - sign * offset

a = to_utc(input())
b = to_utc(input())

diff = abs(a - b)

print(diff.seconds // 86400 + diff.days)
