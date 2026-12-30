class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}

        for c, p in prerequisites:
            if c in graph:
                graph[c].append(p)
            else:
                graph[c] = [p]
        
        visit = set()
        def dfs(course):
            if course in visit:
                return False
            if course not in graph:
                return True

            visit.add(course)
            for p in graph[course]:
                if not dfs(p):
                    return False
            
            graph[course] = []
            visit.remove(course)
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True