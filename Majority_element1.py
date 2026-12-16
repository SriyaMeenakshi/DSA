"""

 Majority Element-I
Given an integer array nums of size n, return the majority element of the array.

The majority element of an array is an element that appears more than n/2 times in the array. The array is guaranteed to have a majority element.

Example 1:
Input: nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]

Output: 7

Explanation:

The number 7 appears 5 times in the 9 sized array

Example 2:
Input: nums = [1, 1, 1, 2, 1, 2]

Output: 1

Explanation:

The number 1 appears 4 times in the 6 sized array

"""
nums=input("Enter the array elements separated by space: ").split()
nums=[int(x) for x in nums]
ele=-1
cnt=0
n=len(nums)
for i in nums:
    if cnt==0:
        ele=i
        cnt+=1
    elif ele==i:
        cnt+=1
    else:
        cnt-=1
cnt1=0
for i in nums:
    if ele==i:
        cnt1+=1
if cnt1>n//2:
    print("The majority element is :",ele)
else:
    print("No majority element found")
