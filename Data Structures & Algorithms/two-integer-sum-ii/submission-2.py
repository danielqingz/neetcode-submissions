class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mp = defaultdict()

        for i, n in enumerate(numbers):
            tmp = target - n
            if tmp in mp:
                return [mp[tmp], i+1]
            mp[n] = i + 1
        return []