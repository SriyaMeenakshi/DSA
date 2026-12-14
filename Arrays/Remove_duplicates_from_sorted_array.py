"""
You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

Your task is to:

Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
Return k.

"""
nums = input("Enter the sorted array elements separated by space: ").split()
nums = [int(x) for x in nums]
i=0
j=1
while j<len(nums):
    if nums[i]>=nums[j]:
        j+=1
    else:
        i+=1
        nums[i],nums[j]=nums[j],nums[i]

print("The array after removing duplicates is:", nums[:i+1])
print("The number of distinct elements is:", i+1)