l = [12, 43, 53, 67, 34, 1]
largest = float('-inf')
second = float('-inf')

for i in l:
    if i > largest:
        second = largest      # purana largest ab second
        largest = i
    elif i > second and i != largest:
        second = i

print(second)
