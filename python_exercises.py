# STRING EXERCISES #

'''
Q1: Create a string made of the first, middle, and last character.

Practice Problem: Write a program to create a new string made of an input string’s first, middle, and last characters.

Given Input: str1 = "James"
Expected Output: Jms

Brainstorm:

I'll create a function called result. In the function I'll get the first and last characters. For middle poistion, 
i'll first find the middle position, then use that to find the character. Lastly, I'll concatenate the first, middle and last for the result.
'''

n = ''

def result(n):
    for i in n:
        first = n[0]
        last = n[-1]

        # find the middle position index
        middle_pos = len(n) // 2
        middle = n[middle_pos]

    result = first + middle + last
    print(result)

result('James')

'''
Q2: Create a string made of the middle three characters

Practice Problem: Write a program to create a new string made of the middle three characters of an input string of odd length.

Given Input: str1 = "JhonDipPeta"

Expected Output: Dip
'''