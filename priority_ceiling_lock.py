
# priority_ceiling_lock.py
# Resource Lock With Priority Ceiling Protocol (conceptual demo)

class Lock:
    def __init__(self, ceiling):
        self.ceiling = ceiling
        self.holder = None

    def acquire(self, task_id, task_prio):
        if self.holder is None:
            self.holder = task_id
            return True
        return False

    def release(self, task_id):
        if self.holder == task_id:
            self.holder = None
