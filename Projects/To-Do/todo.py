from task import Task
class Todo:
    def __init__(self):
        self.tasks = []
        #self.title = title

    def add_task(self, task):
        if task not in self.tasks:
            self.tasks.append(task)
            print(f'Added task {task} to your list of tasks')
            print(self.tasks)

    def view_tasks(self):
       return self.tasks

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_completed()
            return True
        return False

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]