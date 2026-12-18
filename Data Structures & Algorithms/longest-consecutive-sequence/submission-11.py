class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        check=set(nums)
        answer=1
        for num in check:
            if num-1 in check:
                continue
            else:
                counter=1
                while num+1 in check:
                    counter+=1
                    num+=1
                answer=max(answer,counter)
        return answer
