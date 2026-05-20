import uuid
from DTOs.payload import Payload
import traceback
class Task:
    def __init__(self):
        self.id = str(uuid.uuid4())
        self.payload = Payload()
        self.errors = []
    
    def exec_func(self,func) -> bool:
        try:
            func()
            return True
        except Exception:
            error = traceback.format_exc()
            self.errors.append(error)

            return False

        

        
