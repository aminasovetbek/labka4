import json
import sys

data = json.loads(sys.stdin.readline())
q = int(sys.stdin.readline())

def serialize(v):
    return json.dumps(v, separators=(',', ':'))

for _ in range(q):
    query = sys.stdin.readline().strip()
    cur = data
    i = 0
    ok = True
    
    while i < len(query):
        if query[i] == '.':
            i += 1
        
        start = i
        while i < len(query) and query[i] not in '.[':
            i += 1
        key = query[start:i]
        
        if key:
            if isinstance(cur, dict) and key in cur:
                cur = cur[key]
            else:
                ok = False
                break
        
        while i < len(query) and query[i] == '[':
            i += 1
            start = i
            while i < len(query) and query[i] != ']':
                i += 1
            if i == len(query):
                ok = False
                break
            
            idx = int(query[start:i])
            i += 1  
            
            if isinstance(cur, list) and 0 <= idx < len(cur):
                cur = cur[idx]
            else:
                ok = False
                break
    
    if ok:
        print(serialize(cur))
    else:
        print("NOT_FOUND")