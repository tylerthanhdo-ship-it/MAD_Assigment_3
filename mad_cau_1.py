#Đỗ Quốc Thành HE210717 và Lê Huy Dũng HE211537 
#1.1
def next(s):
    s = list(s)
    i = len(s) - 1
    while i >= 0 and s[i] == 'c':
        s[i] = 'a'
        i -= 1
    if i < 0:
        return 'a' * (len(s) + 1)
    s[i] = chr(ord(s[i]) + 1)
    return ''.join(s)

#1.2
def prev(s):
    s = list(s)
    i = len(s) - 1
    while i >= 0 and s[i] == 'a':
        s[i] = 'c'
        i -= 1
    if i < 0:
        return 'c' * (len(s) + 1)
    s[i] = chr(ord(s[i]) - 1)  
    return ''.join(s)

#1.3
def inputstring(s='aaaa'):
    c = len(s)
    print("//Start of def inputstring() with initial string:", s)
    while c > 0:
        print(s)
        s = next(s)
        c -= 1
    print("//End of def inputstring()")
    return s

def has_inputstring(target, start='aaa', n=4):
    current = start
    for i in range(n):
        if current == target:
            print(f"Found '{target}' at step {i} starting from '{start}'")
            return i
        current = next(current)

    print(f"'{target}' not found in {n} steps starting from '{start}'")
    return -1

# Example usage instead of interactive input
inputstring('aaaa')
has_inputstring('abc', start='aaa', n=6)

#test def next()
print(next("aab"))
print(next("accc"))
print(next("bcc"))

#test def prev()
print(prev("aab"))
print(prev("accc"))
print(prev("bcc"))    

