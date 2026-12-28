class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereqs = {}

        for a, b in prerequisites:
            prereqs.setdefault(a, set()).add(b)
        
        visited = set()
        visiting = set()
        
        ans = []

        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True

            visiting.add(course)

            for prereq in prereqs.get(course, []):
                # TODO: Detect unsuccessful DFS
                if not dfs(prereq):
                    return False

            visiting.remove(course)
            visited.add(course)

            # TODO: Record the course
            ans.append(course)

            return True

        for i in range(numCourses):
            # TODO: Return [] if a cycle is detected
            if not dfs(i):
                return []

        return ans