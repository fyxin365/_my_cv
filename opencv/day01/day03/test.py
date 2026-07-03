s = "abcab"
b = ""
c = s[0]
count = 0
for i in s:
    if count <2:
        b += i
        if i==c:
            count+=1
b = b[:-1]
d = True
if len(s)%len(b) == 0:
    print(d)
else:
    d = False
    print(d)