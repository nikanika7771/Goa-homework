# Write a function that takes a single non-empty string of only
#  lowercase and uppercase ascii letters (word) as its argument, and returns an ordered 
# list containing the indices of all capital (uppercase) letters in the string.
def capitals(word):
    result = []
    for i in range(len(word)):
        if 'A' <= word[i] <= 'Z':
            result.append(i)
    return result


# You will be given an array and a limit value. You must check that all values in the array are below or
#  equal to the limit value. If they are, return true. Else, return false.
# You can assume all values in the array are numbers.

def small_enough(array, limit):
    for num in array:
        if num > limit:
            return False
    return True


# Write a function which takes a number as input and returns the sum of the absolute value of each of the number's decimal digits.

# For example: (Input --> Output)

# 10 --> 1
# 99 --> 18
# -32 --> 5
# Let's assume that all numbers in the input will be integer values.

def sum_digits(n: int) -> int:
    total = 0
    for digit in str(abs(n)):
        total += int(digit)
    return total


# The two oldest ages function/method needs to be completed. It should take an array of numbers as its ar
# gument and return the two highest numbers within the array. The returned value should be an array in the format [second oldest age,  oldest age].

# The order of the numbers passed in could be any order. The array will always include at least 2 items
# . If there are two or more oldest age, then return both of them in array format.

# For example (Input --> Output):

# [1, 2, 10, 8] --> [8, 10]
# [1, 5, 87, 45, 8, 8] --> [45, 87]
# [1, 3, 10, 0]) --> [3, 10]
def two_oldest_ages(ages):
    return sorted(ages)[-2:]


# The first input array is the key to the correct answers to an exam, like ["a", "a", "b", "d"]. The
#  second one contains a student's submitted answers.

# The two arrays are not empty and are the same length. Return the score for this array of answers,
#  giving +4 for each correct answer, -1 for each incorrect answer, and +0 for each blank answer, represented
#  as an empty string (in C the space character is used).

# If the score < 0, return 0.

# For example:

#     Correct answer    |    Student's answer   |   Result         
#  ---------------------|-----------------------|-----------
#  ["a", "a", "b", "b"]   ["a", "c", "b", "d"]  →     6
#  ["a", "a", "c", "b"]   ["a", "a", "b", "" ]  →     7
#  ["a", "a", "b", "c"]   ["a", "a", "b", "c"]  →     16
#  ["b", "c", "b", "a"]   ["" , "a", "a", "c"]  →     0
def check_exam(arr1, arr2):
    score = 0
    for i in range(len(arr1)):
        if arr2[i] == "":
            continue
        elif arr2[i] == arr1[i]:
            score += 4
        else:
            score -= 1
    return max(0, score)