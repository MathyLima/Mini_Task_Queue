from Entities.task import Task
from DTOs.task_execution import TaskExecution
from Components.queue.queue_manager import QueueManager

class Producer:
    def __init__(self,queue_name):
        self.queue_name = queue_name
        self.queue_manager = QueueManager()
        self.queue_manager.declare_queue(self.queue_name)

    def publish_task(self,func):
        task = Task()
        task_exec = TaskExecution(task,func)
        self.queue_manager.get_queue(self.queue_name).enqueue(task_exec)

        
        
