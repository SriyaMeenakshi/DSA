"""
Given an integer array of size n containing distinct values in the range from 0 to n (inclusive), return the only number missing from the array within this range.

Example 1:
Input: nums = [0, 2, 3, 1, 4]

Output: 5

Explanation:

nums contains 0, 1, 2, 3, 4 thus leaving 5 as the only missing number in the range [0, 5]

"""
nums = input("Enter the array elements separated by space: ").split()
nums = [int(x) for x in nums]
n=len(nums)
total=n*(n+1)//2
sum=0
for i in nums:
    sum+=i
missing=total-sum
print("The missing number is:", missing)
