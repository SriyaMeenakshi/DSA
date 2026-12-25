"""
3 Sum
Given an integer array nums. Return all triplets such that:

i != j, i != k, and j != k
nums[i] + nums[j] + nums[k] == 0.
Notice that the solution set must not contain duplicate triplets. One element can be a part of multiple triplets. The output and the triplets can be returned in any order.

Example 1:
Input: nums = [2, -2, 0, 3, -3, 5]

Output: [[-2, 0, 2], [-3, -2, 5], [-3, 0, 3]]

Explanation:

nums[1] + nums[2] + nums[0] = 0

nums[4] + nums[1] + nums[5] = 0

nums[4] + nums[2] + nums[3] = 0

Example 2:
Input: nums = [2, -1, -1, 3, -1]

Output: [[-1, -1, 2]]

Explanation:

nums[1] + nums[2] + nums[0] = 0

Note that we have used two -1s as they are separate elements with different indexes

But we have not used the -1 at index 4 as that would create a duplicate triplet
"""
nums=input("Enter the array elements separated by space: ").split()
nums=[int(i) for i in nums]
nums.sort()
ans=[]
for i in range(len(nums)):
    if i>0 and nums[i]==nums[i-1]:
        continue
    j=i+1
    k=len(nums)-1
    while j<k:
        sum=nums[i]+nums[j]+nums[k]
        if sum==0:
            ans.append([nums[i],nums[j],nums[k]])
            j+=1
            k-=1
            while j<k and nums[j]==nums[j+1]:
                j+=1
            while j<k and nums[k]==nums[k-1]:
                k-=1
        elif sum<0:
            j+=1
        else:
            k-=1
print(ans)