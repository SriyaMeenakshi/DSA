"""
Print the matrix in spiral manner
Given an M * N matrix, print the elements in a clockwise spiral manner.

Return an array with the elements in the order of their appearance when printed in a spiral manner.

Example 1:
Input: matrix = [[1, 2, 3], [4 ,5 ,6], [7, 8, 9]]

Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

Explanation:

The elements in the spiral order are 1, 2, 3 -> 6, 9 -> 8, 7 -> 4, 5

Example 2:
Input: matrix = [[1, 2, 3, 4], [5, 6, 7, 8]]

Output: [1, 2, 3, 4, 8, 7, 6, 5]

Explanation:

The elements in the spiral order are 1, 2, 3, 4 -> 8, 7, 6, 5
"""
matrix=input("Enter the matrix row-wise with elements separated by space and rows separated by semicolon: ").split(';')
matrix=[list(map(int,row.split())) for row in matrix]
arr=[]
rows=len(matrix)
cols=len(matrix[0])
top=0
bottom=rows-1
left=0
right=cols-1
while top<=bottom and left<=right:
    #right
    for i in range(left,right+1):
        arr.append(matrix[top][i])
    top+=1
    #down
    for i in range(top,bottom+1):
        arr.append(matrix[i][right])
    right-=1
    #left
    if top<=bottom:
        for i in range(right,left-1,-1):
            arr.append(matrix[bottom][i])
        bottom-=1
    #up 
    if left<=right:
        for i in range(bottom,top-1,-1):
            arr.append(matrix[i][left])
        left+=1
print("The elements in spiral order are:",arr)
    