from Components.queue.queue_manager import QueueManager
from Components.task.task_manager import Task_Manager
import time
class Worker:
    def __init__(self,queue_name,interval):
        self.queue_name = queue_name
        self.interval = interval
        
    def initialize_worker(self):
        queue_manager = QueueManager() 
        self.task_manager = Task_Manager(queue_manager.get_queue(self.queue_name))
    
        while(True):
            self.task_manager.exec_task()
            time.sleep(self.interval)


