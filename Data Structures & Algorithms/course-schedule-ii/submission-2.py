class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        course_dict = {i:[] for i in range(numCourses)}

        for course, prereq in prerequisites:
            course_dict[course].append(prereq)

        visit = set() # all the courses in the current DFS path
        visited = set()
        output = []
        def dfs(crs):
            if crs in visit:
                return []
            if crs in visited:
                return output
            
            visit.add(crs)
            for pre in course_dict[crs]:
                if dfs(pre) == []:
                    return []
            visit.remove(crs)
            visited.add(crs)
            if crs not in output:
                output.append(crs)
            # return output

        for course in range(numCourses):
            if dfs(course) == []:
                return []
        return output
                   