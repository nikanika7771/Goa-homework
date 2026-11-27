def multiply (operation):
    return 2 * operation(5, 10)



def add(num1, num2):
    return num1 + num2


result = multiply(add)
print(result)