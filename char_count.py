s = "banana apple"
count = {}

for ch in s:
    if ch == " ":
       continue
    if ch in count:
        count[ch] +=1
        
    else:
        count[ch] =1
        

print(count)
