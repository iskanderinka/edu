# создаем чикл
while True:
    # вводим число
    secret = int(input(""))
    # проверяем какой блок условий сработает
    if secret > 42:
        print("меньше")
        continue
    elif secret < 42:
        print("больше")
        continue
    elif secret == 42:
        print("верно")
        break