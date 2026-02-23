import json

a = json.loads(input())
b = json.loads(input())

diffs = []

def serialize(v):
    return json.dumps(v, separators=(',', ':'))

def compare(x, y, path=""):
    if isinstance(x, dict) and isinstance(y, dict):
        keys = set(x) | set(y)
        for k in keys:
            new_path = f"{path}.{k}" if path else k
            if k not in x:
                diffs.append((new_path, "<missing>", serialize(y[k])))
            elif k not in y:
                diffs.append((new_path, serialize(x[k]), "<missing>"))
            else:
                compare(x[k], y[k], new_path)
    else:
        if x != y:
            diffs.append((path, serialize(x), serialize(y)))

compare(a, b)

if not diffs:
    print("No differences")
else:
    for p, old, new in sorted(diffs):
        print(f"{p} : {old} -> {new}")