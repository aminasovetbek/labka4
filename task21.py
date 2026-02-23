import importlib
import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    q = int(input_data[0])
    idx = 1
    
    for _ in range(q):
        module_path = input_data[idx]
        attr_name = input_data[idx + 1]
        idx += 2
        
        try:
            module = importlib.import_module(module_path)
            
            if hasattr(module, attr_name):
                attr = getattr(module, attr_name)
                if callable(attr):
                    print("CALLABLE")
                else:
                    print("VALUE")
            else:
                print("ATTRIBUTE_NOT_FOUND")
                
        except ImportError:
            print("MODULE_NOT_FOUND")

if __name__ == "__main__":
    solve()