from collections import deque

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        num_set = set(nums)
        graph = {}
        for i in num_set:
            #check node avalable
            left = right = i
            if i-1 in num_set:
                left = i-1
            if i+1 in num_set:
                right = i+1
            if left != right:
                #create node if not exist
                if graph.get(left) is None:
                    graph[left] = [left, right]
                if graph.get(right) is None:
                    graph[right] = [left, right]
                #create link
                left_most = graph[left][0] #2
                right_most = graph[right][1] #5
                graph[left_most][1] = right_most #2: [2,5]
                graph[right_most][0] = left_most #5: [2,5]

                #{2:[2,3], 3[2,3]}
                #{2:[2,5], 3[2,3], 5[2:5]}
        max_len = 1
        for k,v in graph.items():
            length = v[1]-v[0] + 1
            if length > max_len:
                max_len = length
        return max_len


                    