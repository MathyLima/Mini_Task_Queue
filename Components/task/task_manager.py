from Entities.task import Task
from DTOs.task_execution import TaskExecution
class Task_Manager:
    def __init__(self,queue):
        self.tasks = []
        self._initialized = True
        self.queue = queue


    def change_task_status(self,id,status) -> bool:
        for task in self.tasks:
            if task.id == id:
                task.status = status
                return True
        return False
        
    def exec_task(self):
        if(self.queue.verify_queue('pending')):
            task = self.queue.dequeue('pending')
            self.change_task_status(task.id,'running')
            self.queue.enqueue(task)
            if not task.task.exec_func(task.func):
                self.change_task_status(task.id,'failed')
                self.queue.enqueue(task)
                return task.errors
            self.queue.dequeue(task.status)
            return True


    def initialize_task(self,func,post_queue):
        task = Task(post_queue)
        task_exec = TaskExecution(task,func)
    
        self.tasks.append(task_exec)

        
