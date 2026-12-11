from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q=deque(students)
        i=0
        failedattempts=0
        while q and failedattempts<len(q):
            if sandwiches[i]==q[0]:
                q.popleft()
                i+=1
                failedattempts=0
            else:
                q.append(q.popleft())
                failedattempts+=1

        
        return len(q)
