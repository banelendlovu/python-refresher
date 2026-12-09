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

Brainstorm:

1. Check the length of the string to assess if it's odd or even
2. If it's odd, i'll first find the middle poistion index
3. Use the index to identify the index position before and after the middle index 
4. For the one before the middle index, i'll seubtract 1 == first index
5. For the one after the middle index, i'll add 1 == third index
6. Use those index positions to identify the characters
7. Concatenate the characters and print
8. If the string is even, i'll make a print statement saying that the string length is even  

'''

x = ''

def middle_three(x):

    if len(x) % 2 != 0 and len(x) >= 3:
        middle_pos = len(x) // 2 # middle position
        middle_char = x[middle_pos]

        first_pos = middle_pos - 1
        first_char = x[first_pos]

        third_pos = middle_pos + 1
        third_char = x[third_pos]

        result = first_char + middle_char + third_char
        print(result)

    else:
        print('Input string must have an odd length of at least 3')

middle_three('JhonDipPeta')


'''
Q3: Append new string in the middle of a given string

Practice Problem: Given two strings, s1 and s2, create a new string by appending s2 in the middle of s1.

Given Input: 
s1 = "Ault" 
s2 = "Kelly"

Expected Output: 
AuKellylt

Brainstorm:

1. Find the middle position of string 1
2. Identify the first and last part using slicing
2. Concatenate the first of string 1, string 2 and last part of string 1

'''

def new_string(x, y):
    # middle position of x
    middle_pos = len(x) // 2

    first_part =  x[:middle_pos]
    last_part = x[middle_pos:]

    result = first_part + y + last_part
    print(result)

new_string("Ault", "Kelly")

'''
Q4: Create a new string made of the first, middle, and last characters of each input string

Practice Problem: Given two strings, s1 and s2, create a new string from the first, middle, and last characters of each input string.

Given Input: 

s1 = "America" 
s2 = "Japan"

Expected Output: AJrpan

Brainstorm:

1. Identify the first and last characters of each string
2. Identify the middle position and character of each string
3. Concatenate the characters of each strings by position
4. Handle empty strings (edge case)

'''

def combined_string(a, b):

    # Handle empty strings
    if not a.strip() or not b.strip():
        print('String is empty or contains only whitespace')

    else:
        # first characters of each string
        first_a = a[0]
        first_b = b[0]

        # middle characters of each string
        mid_a = a[len(a) // 2]
        mid_b = b[len(b) // 2]

        # last characters of each string
        last_a = a[-1]
        last_b = b[-1]

        result = first_a + first_b + mid_a + mid_b + last_a + last_b
        print(result)

combined_string("America", "Japan")