# This is a sample Python script.
from todo import Todo
from task import Task
# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def menu():
    app = Todo()

    while True:
        print("\nWelcome To Your To Do List")
        print("\nEnter Any Option of Your Choice")
        print("1. Add New Task")
        print("2. Display All Task")
        print("3. Mark Task as Completed")
        #print("4. Edit Task")
        print("4. Delete Task")
        print("5. Exit Task")

        option = input('\nEnter Your Option: ')
        if option == '1':
            some_thing = input('\nEnter Task Name: ')
            new_task = Task(some_thing)
            app.add_task(new_task)
        elif option == '2':
            tasks = app.view_tasks()
            if not tasks:
                print('No tasks yet')
            else:
                print('Your task is/are below')
                for idx, task in enumerate(app.tasks, 1):
                    print(f'{idx}. {task}')
        elif option == '3':
            tasks = app.view_tasks()
            for idx,task in enumerate(tasks, 1):
                print(f'{idx}. {task}')
            try:
                index = int(input('\nEnter Index of Task you want to View: '))
                if app.complete_task(index):
                    print('task marked as completed')
                else:
                    print('invalid task number')
            except ValueError:
                print('invalid input')

        elif option == '4':
            tasks = app.view_tasks()
            for idx, task in enumerate(tasks, 1):
                print(f'{idx}. {task}')
            try:
                index = int(input('\nEnter Index of Task you want to delete: '))
                if app.delete_task(index):
                    print('Deleted the chosen task')
                else:
                    print('invalid task number')
            except ValueError:
                print('invalid input')


        elif option == '5':
            print("Exiting .....")
            break
        else:
            print("Invalid Option")

if __name__ == '__main__':
    menu()