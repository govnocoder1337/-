import os
import time
print("Программа создана бесплатно. ", " Без поддержки.", sep="|")

happy = input("Вы веселик? ")

if happy == "нет":
    print("я такой печалик когда кто то плачет")
if happy == "да":
    print("я такой веселик когда все иначе")
else:
    print("ответь да или нет")
    happy2 = input("Вы веселик? ")
    if happy2 == "нет":
        print("я такой печалик когда кто то плачет")
    if happy2 == "да":
        print("я такой веселик когда все иначе")
    else:
        login = os.getlogin()
        time.sleep(2)
        print("Я ТЕБЯ ВИЖУ,", login)
