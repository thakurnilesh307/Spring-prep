'''NO 1'''

#List in context
nums = [1,2,3,4,5,6]

#Sum numbers in a list
total = sum(nums)
print(total)

#Manual sum
summation = 0

for num in nums:
    summation += nums[num - 1]

print(summation)

'''NO 2'''

#List in context
fruits = ["apple", "banana", "banana", "berry", "apple", "banana", "kiwi", "apple", "kiwi"]

#Counting frequencies
from collections import Counter
freq = Counter(fruits)
print(freq)

#Manual frequency
freq = {}
for fruit in fruits:
    if fruit in freq:
        freq[fruit] += 1
    else:
        freq[fruit] = 1

print(freq)



