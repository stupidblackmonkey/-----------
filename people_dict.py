people = {}

while True:
    print('1 - установить/изменить адрес')
    print('2 - удалить запись')
    print('3 - показать словарь')
    print('4 - выход')
    choice = input('Выберите: ').strip()

    if choice == '1':
        name = input('Имя: ').strip()
        address = input('Адрес: ').strip()
        people[name] = address
        print('Готово')
    elif choice == '2':
        name = input('Имя для удаления: ').strip()
        if name in people:
            del people[name]
            print('Удалено')
        else:
            print('Нет такого человека')
    elif choice == '3':
        if len(people) == 0:
            print('Словарь пуст')
        else:
            for name in people:
                print(name + ': ' + people[name])
    elif choice == '4':
        break
    else:
        print('Неверная команда')
