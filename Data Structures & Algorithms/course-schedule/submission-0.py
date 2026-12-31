class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        course_dict = {i:[] for i in range(numCourses)}

        for course, prereq in prerequisites:
            course_dict[course].append(prereq)

        visit = set() # all the courses in the current DFS path

        def dfs(crs):
            if crs in visit:
                return False
            if course_dict[crs] == []:
                return True
            
            visit.add(crs)
            for pre in course_dict[crs]:
                if not dfs(pre):
                    return False
            visit.remove(crs)
            course_dict[crs] = []
            return True

        for course in range(numCourses):
                if not dfs(course):
                    return False
        return True

        