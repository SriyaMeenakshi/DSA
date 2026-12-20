"""
Sort an array of 0's 1's and 2's
Given an array nums consisting of only 0, 1, or 2. Sort the array in non-decreasing order.

The sorting must be done in-place, without making a copy of the original array.

Example 1:
Input: nums = [1, 0, 2, 1, 0]

Output: [0, 0, 1, 1, 2]

Explanation:

The nums array in sorted order has 2 zeroes, 2 ones and 1 two

Example 2:
Input: nums = [0, 0, 1, 1, 1]

Output: [0, 0, 1, 1, 1]

Explanation:

The nums array in sorted order has 2 zeroes, 3 ones and zero twos
"""
nums=input("Enter the array of 0's, 1's and 2's separated by space: ").split()
nums=[int(i) for i in nums]
left=0
right=len(nums)-1
curr=0
while curr<=right:
    if nums[curr]==0:
        nums[left],nums[curr]=nums[curr],nums[left]
        left+=1
        curr+=1
    elif nums[curr]==2:
        nums[right],nums[curr]=nums[curr],nums[right]
        right-=1
        
    elif nums[curr]==1:
        curr+=1
print("The sorted array is:",nums)