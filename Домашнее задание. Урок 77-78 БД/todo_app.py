import sqlite3

def add_task(task):
    conn = sqlite3.connect('todos.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO todos (task) VALUES (?)', (task,))
    conn.commit()
    conn.close()

def view_tasks():
    conn = sqlite3.connect('todos.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM todos')
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def display_menu():
    print("Список дел")
    print("1. Добавить дело")
    print("2. Посмотреть дела")
    print("3. Выход")

def main():
    create_table()

    while True:
        display_menu()
        choice = input("Выберите действие: ")

        if choice == '1':
            task = input("Введите дело: ")
            add_task(task)
            print("Дело добавлено!")

        elif choice == '2':
            tasks = view_tasks()
            print("Ваши дела:")
            if tasks:
                for id, task in tasks:
                    print(f"{id}. {task}")
            else:
                print("Дела отсутствуют.")

        elif choice == '3':
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор, попробуйте снова.")

if __name__ == "__main__":
    main()