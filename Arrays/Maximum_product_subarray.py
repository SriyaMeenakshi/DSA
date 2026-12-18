"""
Maximum Product Subarray in an Array
Given an integer array nums. Find the subarray with the largest product, and return the product of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
Input: nums = [4, 5, 3, 7, 1, 2]

Output: 840

Explanation:

The largest product is given by the whole array itself

Example 2:
Input: nums = [-5, 0, -2]

Output: 0

Explanation:

The largest product is achieved with the following subarrays [0], [-5, 0], [0, -2], [-5, 0, -2].

"""
nums=input("Enter the array elements separated by space: ").split()
nums=[int(x) for x in nums]
maxproduct=nums[0]
currmax=nums[0]
currmin=nums[0]
for i in range(1,len(nums)):
    prevmax=currmax
    prevmin=currmin
    currval=nums[i]
    currmax=max(currval,prevmax*currval,prevmin*currval)
    currmin=min(currval,prevmax*currval,prevmin*currval)
    if currmax>maxproduct:
        maxproduct=currmax
print("The maximum product of the subarray is :",maxproduct)
