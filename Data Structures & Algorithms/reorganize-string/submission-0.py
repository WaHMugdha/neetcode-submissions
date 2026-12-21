class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s) # Hashmap of each character
        maxheap = [[-cnt, char]for char, cnt in count.items()]

        # turn the list into heap
        heapq.heapify(maxheap) # O(n)

        prev = None
        res = ""

        while maxheap or prev:
            if prev and not maxheap:
                return ""
            cnt, char = heapq.heappop(maxheap)
            res += char
            cnt += 1

            if prev:
                heapq.heappush(maxheap, prev)
                prev = None
            if cnt != 0:
                prev = [cnt, char]

        return res