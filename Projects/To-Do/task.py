class Task:
    def __init__(self, task):
        self.task = task
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def __str__(self):
        status = '-'
        if self.completed:
            status = '%'
        else:
            status = 'x'

        return f'{status} {self.task}'
