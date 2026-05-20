from Components.task.task_manager import Task_Manager

class Queue:
    def __init__(self,name):
        self.id = name
        self.pending_tasks = []
        self.running_tasks = []
    

    def enqueue(self,task):
        if task.status == 'failed' and task.retrys < 5:
            task.retrys += 1
            self._get_queue('pending').append(task)
            return
        self._get_queue(task.status).append(task)
        
    def _get_queue(self,queue):
        if queue == 'pending':
            return self.pending_tasks
        if queue == 'running':
            return self.running_tasks
    
    def verify_queue(self, queue_name) -> bool:
        return bool(self._get_queue(queue_name))
    def dequeue(self,queue):
        if len(self._get_queue(queue)) == 0:
            return None
        return self._get_queue(queue).pop(0)    
    