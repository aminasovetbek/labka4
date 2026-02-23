import sys

def solve():
    try:
        line1 = sys.stdin.readline().split()
        if not line1: return
        x1, y1 = map(float, line1)
        
        line2 = sys.stdin.readline().split()
        if not line2: return
        x2, y2 = map(float, line2)
    except ValueError:
        return

    y1_abs = abs(y1)
    y2_abs = abs(y2)
    
    res_x = x1 + (x2 - x1) * y1_abs / (y1_abs + y2_abs)
    res_y = 0.0
    print(f"{res_x:.10f} {res_y:.10f}")

if __name__ == "__main__":
    solve()