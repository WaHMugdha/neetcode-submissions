class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def first():
            low = 0
            high = len(nums) - 1

            while low <= high:
                mid = (low + high)//2   
                if nums[mid] == target:
                    if mid == 0:
                        return 0
                    elif nums[mid-1] < target:
                        return mid
                    else:
                        high = mid -1
                    
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1

            return -1
        
        def last():
            low = 0
            high = len(nums) - 1

            while low <= high:
                mid = (low + high)//2   
                if nums[mid] == target:
                    if mid == len(nums) - 1:
                        return mid
                    
                    if nums[mid + 1] > nums[mid]:
                        return mid
                    else:
                        low = mid + 1
                    
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1

            return -1

        first = first()
        last = last()

        return [first, last]


        
        
            
        

