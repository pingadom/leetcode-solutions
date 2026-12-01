import heapq

class TaskManager:

    def __init__(self, tasks: List[List[int]]):
        self.t = {}
        for ui,ti,pi in tasks:
            self.t[ti] = (pi,ui)
        self.tasks = [(-p,-t) for _,t,p in tasks]
        heapq.heapify(self.tasks)
        
    def add(self, userId: int, taskId: int, priority: int) -> None:
        heapq.heappush(self.tasks,(-priority,-taskId))
        self.t[taskId] = (priority,userId)

    def edit(self, taskId: int, newPriority: int) -> None:
        self.t[taskId] = (newPriority,self.t[taskId][1])
        heapq.heappush(self.tasks,(-newPriority,-taskId))
        
    def rmv(self, taskId: int) -> None:
        del self.t[taskId]

    def execTop(self) -> int:
        while self.tasks:
            p,t = self.tasks[0]
            p,t = -p,-t
            if t not in self.t or p != self.t[t][0]:
                heapq.heappop(self.tasks)
            else:
                break
        if self.tasks:
            _,tid = heapq.heappop(self.tasks)
            uid = self.t[-tid][1]
            del self.t[-tid]
            return uid
        return -1


# Your TaskManager object will be instantiated and called as such:
# obj = TaskManager(tasks)
# obj.add(userId,taskId,priority)
# obj.edit(taskId,newPriority)
# obj.rmv(taskId)
# param_4 = obj.execTop()