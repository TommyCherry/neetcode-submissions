class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereqs = {}

        for a, b in prerequisites:
            prereqs.setdefault(a, set()).add(b)
        
        visited = set()
        visiting = set()
        ans = []

        def dfs(i):
            if i in visiting:
                return False
            if i in visited:
                return True
            
            visiting.add(i)

            if i in prereqs:
                for course in prereqs[i]:
                    if not dfs(course):
                        return False
            
            visiting.remove(i)
            visited.add(i)
            
            ans.append(i)

            return True

        

        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return ans