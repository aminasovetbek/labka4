def reverse(s):
    for i in range(len(s) - 1, -1, -1):
        yield s[i]
s = input()
for ch in reverse(s):
    print(ch, end = "")

class Reverse:
    def __init__(self, string):
        self.string = string

    def __iter__(self):
        for i in range(len(self.string)-1, -1, -1):
            yield self.string[i]


s = input()
for ch in Reverse(s):
    print(ch, end="")

