numbers = []

for i in range(10):
    num = int(input(f"შეიყვანეთ {i + 1}-ე რიცხვი: "))
    numbers.append(num)

even_numbers = [num for num in numbers if num % 2 == 0]

print("ლუწი რიცხვების სია:", even_numbers)


#2
words = ["apple", "banana", "cherry", "python", "code"]

uppercase_words = [word.upper() for word in words]

print("დიდი ასოებით:", uppercase_words)



#3
try:
    num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
    num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))
    result = num1 / num2
except ValueError:
    print("შეცდომა: გთხოვთ, შეიყვანოთ მხოლოდ რიცხვები.")
except ZeroDivisionError:
    print("შეცდომა: ნულზე გაყოფა დაუშვებელია.")
else:
    print("გაყოფის შედეგი:", result)

    #4

try:
    age = int(input("შეიყვანეთ თქვენი ასაკი: "))
except ValueError:
    print("შეცდომა: გთხოვთ, ასაკი შეიყვანოთ მთელი რიცხვით.")
else:
    print("5 წლის შემდეგ იქნებით:", age + 5)