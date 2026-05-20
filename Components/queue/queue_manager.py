from Entities.queue import Queue
class QueueManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self,"_initialized"):
            return
        self.queues = {}
        self._initialized = True

    def declare_queue(self,name) -> bool:
        if name in self.queues:
            return False
        self.queues[name] = Queue(name)
        return True
    
    def get_queue(self,queue_name) -> Queue:
        return self.queues.get(queue_name)
