# 1) შექმენით person ობიექტი სადაც გექნებათ განთავსებული მინიმუმ 5 თქვენთვის სასურველი კუთვნილება,
# შემდგომ ტერმინალში გამოიტანეთ მთლიანი ობიექტი, მარტო keys, მარტო values და შემდგომ აბსოლიტურად ყველა key და value (.items()).

person = {
    "saxeli": "nika",
    "gvari": "gurckaia",
    "asaki": 16,
    "qalaqi": "abasha",
    "hobby": "kataoba"
}

print(person)
print(person.keys())
print(person.values())

for key, value in person.items():
    print(key, value)

#2) შექმენით ობიექტი სახელად book, მასში გქონდეთ მინიმუმ 5 კუთვნილება, თქვენი დავალებაა, რომ ამ ობიექტში შეცვალოთ რაიმე 2 კუთვნილება და
#  დაამატოთ კიდევ 2 ახალი კუთვნილება, ასევე წაშალეთ რაიმე ერთი კუთვნილება ობიექტიდან, საბოლოოდ ტერმინალში გამოიტანეთ მთლიანი ობიექტი.
book = {
    "satauri": "didi ostatis marjvena",
    "avtori": "konstantine gamsaxurdia",
    "gverdebi": 280,
    "fasi": 24,
    "yda": "magari"
}

book["gverdebi"] = 296
book["fasi"] = 27

book["gamomcemloba"] = "intellecti"
book["gamocemis_weli"] = "Armaxsovs"

book.pop("yda")

print(book)