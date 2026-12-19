"""
Palindrome Check
You are given a string s. Return true if the string is palindrome, otherwise false.

A string is called palindrome if it reads the same forward and backward.

Example 1:
Input : s = "hannah"

Output : true

Explanation :

The given string when read backward is -> "hannah", which is same as when read forward.

Hence answer is true.

Example 2:
Input : s = "aabbaaa"

Output : false

Explanation :

The given string when read backward is -> "aaabbaa", which is not same as when read forward.

Hence answer is false.
"""
def isPalindrome(s):
    i=0
    j=len(s)-1
    while i<=j:
        if s[i]==s[j]:
            i+=1
            j-=1
        else:
            return False
    return True

if __name__ == "__main__":
    s=input("Enter the string to check if it is palindrome or not: ")
    if isPalindrome(s):
        print("The given string is a palindrome.")
    else:
        print("The given string is not a palindrome.")