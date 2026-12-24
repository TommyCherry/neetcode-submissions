class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        prereqs = {}

        for a, b in prerequisites:
            if a not in prereqs:
                prereqs[a] = []
            prereqs[a].append(b)
        
        visiting = set()
        visited = set()

        
        def dfs(i, visited):
            if i not in prereqs or i in visited:
                return True
            if i in visiting:
                return False
            
            visiting.add(i)

            for course in prereqs[i]:
                if not dfs(course, visited):
                    return False
            
            visiting.remove(i)
            visited.add(i)
            return True


        for i in range(numCourses):
            if not dfs(i, visited):
                return False
        return True