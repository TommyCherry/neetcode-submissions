class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqs = {}

        for a, b in prerequisites:
            prereqs[a] = prereqs.get(a, set()) | {b}
        
        visited = set()
        visiting = set()
        
        def dfs(course):
            if course in visiting:
                return False
            if course in visited or course not in prereqs:
                return True

            visiting.add(course)

            for prereq in prereqs[course]:
                if not dfs(prereq):
                    return False
            
            visiting.remove(course)
            visited.add(course)

            return True

        for course in prereqs:
            if not dfs(course):
                return False
        
        return True