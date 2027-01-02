# Remove duplicates from a list while keeping the original order

nums = [1, 2, 2, 3, 1]
result = []

for n in nums:
    # Add the number only if we haven't picked it already
    if n not in result:
        result.append(n)

print(result)  # [1, 2, 3]
