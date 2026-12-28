"""
Valid Anagram
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

Example 1:
Input : s = "anagram" , t = "nagaram"

Output : true

Explanation :

We can rearrange the characters of string s to get string t as frequency of all characters from both strings is same.

Example 2:
Input : s = "dog" , t = "cat"

Output : false

Explanation :

We cannot rearrange the characters of string s to get string t as frequency of all characters from both strings is not same.
"""
s=input("Enter the first string: ")
t=input("Enter the second string: ")
freq=[0]*26
for i in s:
    freq[ord(i)-ord('a')]+=1
for i in t:
    freq[ord(i)-ord('a')]-=1
for i in freq:
    if i!=0:
        print("False they are not anagrams")
        break
else:
    print("True they are anagrams")