while True:
    print(" Простой калькулятор")
    print(" Доступные опреации:")
    print("1. Сложение ")
    print("2. Вычитание")
    print('3. Умножение')
    print('4. Деление')
    print('5. выход')

    operation = input('Веберите операцию (1/2/3/4/5): ')
    if operation == '5':
        print('Выход из калькулятора.')
        break
   
    num1 = int(input('Введите первое число: '))
    num2 = int(input('Введите второе число: '))
    if operation == '1':
        print("Результат:", num1 + num2)
    elif operation == '2':
        print("Результат:", num1 - num2)
    elif operation == '3':
        print("Результат:", num1 * num2)
    elif operation == '4':
        if num2 != 0:
            print("Результат:", num1 / num2)
        else:
            print("Ошибка: деление на ноль!")
    else:
        print("Неверный выбор операции")
