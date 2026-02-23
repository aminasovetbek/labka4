import math

R = float(input())
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

dx = x2 - x1
dy = y2 - y1

def inside(x, y):
    return x*x + y*y <= R*R + 1e-12

ts = [0.0, 1.0]

a = dx*dx + dy*dy
b = 2*(x1*dx + y1*dy)
c = x1*x1 + y1*y1 - R*R

D = b*b - 4*a*c

if D >= 0:
    sqrtD = math.sqrt(D)
    t1 = (-b - sqrtD) / (2*a)
    t2 = (-b + sqrtD) / (2*a)
    ts.append(t1)
    ts.append(t2)

ts = [t for t in ts if 0.0 <= t <= 1.0]
ts.sort()

length = 0.0
L = math.hypot(dx, dy)

for i in range(len(ts)-1):
    mid = (ts[i] + ts[i+1]) / 2
    mx = x1 + dx * mid
    my = y1 + dy * mid
    if inside(mx, my):
        length += (ts[i+1] - ts[i]) * L

print("{:.10f}".format(length))