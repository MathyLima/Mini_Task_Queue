class TaskExecution:
    def __init__(self, task, func):

        self.id = task.id
        self.status = "pending"
        self.task = task
        self.func = func
        self.retrys = 0
