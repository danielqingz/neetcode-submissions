class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        mp = defaultdict(int)
        nums.sort()

        for num in nums:
            mp[num] += 1
        
        res = []
        for i in range(len(nums)):
            mp[nums[i]] -= 1
            if i and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, len(nums)):
                mp[nums[j]] -= 1
                if j - 1 > i and nums[j] == nums[j - 1]:
                    continue
                target = -(nums[i] + nums[j])
                if mp[target] > 0:
                    res.append([nums[i], nums[j], target])

            for j in range(i + 1, len(nums)):
                mp[nums[j]] += 1
        return res