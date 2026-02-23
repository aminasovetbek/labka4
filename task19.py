import math
import sys

data = sys.stdin.read().split()
if data:
    R = float(data[0])
    x1, y1 = float(data[1]), float(data[2])
    x2, y2 = float(data[3]), float(data[4])

    d1 = math.hypot(x1, y1)
    d2 = math.hypot(x2, y2)

    gamma = abs(math.atan2(y1, x1) - math.atan2(y2, x2))
    if gamma > math.pi: gamma = 2 * math.pi - gamma

    alpha1 = math.acos(R / d1)
    alpha2 = math.acos(R / d2)
    if gamma <= alpha1 + alpha2:
        ans = math.hypot(x1 - x2, y1 - y2)
    else:
        arc_angle = gamma - alpha1 - alpha2
        ans = math.sqrt(d1**2 - R**2) + math.sqrt(d2**2 - R**2) + arc_angle * R

    print(f"{ans:.10f}")