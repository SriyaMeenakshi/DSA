"""
Trapping Rainwater
Given an array of non-negative integers, height representing the elevation of ground. Calculate the amount of water that can be trapped after rain.

Example 1:
Input: height= [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

Output: 6

Explanation: As seen from the diagram 1+1+2+1+1=6 unit of water can be trapped

Example 2:
Input: height= [4, 2, 0, 3, 2, 5]

Output: 9

Expalanation: 2+4+1+2=9 unit of water can be trapped
"""
height=input("Enter the height of the ground separated by space: ").split()
height=[int(i) for i in height]
leftmax=rightmax=total=0
left=0
right=len(height)-1
while left<right:
    if height[left]<=height[right]:
        if leftmax>height[left]:
            total+=leftmax-height[left]
        else:
            leftmax=height[left]
        left+=1
    else:
        if rightmax>height[right]:
            total+=rightmax-height[right]
        else:
            rightmax=height[right]
        right-=1
print("Total water trapped after rain is:", total)
