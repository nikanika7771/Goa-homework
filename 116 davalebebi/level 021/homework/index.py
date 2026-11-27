def my_map(numbers, func):
    new_list = []
    for num in numbers:
        new_list.append(func(num))
    return new_list


def multiply_by_two(x):
    return x * 2


def square(x):
    return x ** 2


nums = [1, 2, 3, 4, 5]

print("2-ზე გამრავლებული:", my_map(nums, multiply_by_two))
print("კვადრატში აყვანილი:", my_map(nums, square))


#3

def my_filter(numbers, func):
    new_list = []
    for num in numbers:
        if func(num):
            new_list.append(num)
    return new_list


def is_even(x):
    return x % 2 == 0


def greater_than_ten(x):
    return x > 10


nums = [3, 8, 12, 5, 19, 24, 10]

print("ლუწი რიცხვები:", my_filter(nums, is_even))
print("10-ზე მეტი რიცხვები:", my_filter(nums, greater_than_ten))

#4
add = lambda a, b: a + b

num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))

print("ჯამი:", add(num1, num2))

#5
word_length = lambda word: len(word)

words = ["პითონი", "პროგრამირება", "კოდი", "ფუნქცია", "ალგორითმი"]

for w in words:
    print(f"{w} - {word_length(w)} სიმბოლო")

    #6 
    square = lambda x: x ** 2

for i in range(5):
    num = float(input(f"შეიყვანეთ {i + 1}-ე რიცხვი: "))
    print(f"{num}-ის კვადრატია: {square(num)}")
    #7

max_num = lambda a, b: a if a > b else b

num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))

print("უდიდესი რიცხვია:", max_num(num1, num2))

#8
first_char = lambda word: word[0]

words = ["თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი", "გორი"]

for w in words:
    print(f"{w}  {first_char(w)}")