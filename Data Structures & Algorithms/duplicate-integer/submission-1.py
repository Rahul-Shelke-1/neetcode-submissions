class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_table = dict()
        flag = False
        for i in nums:
            if not hash_table.get(i, False):
                hash_table.update({i: True})
            else:
                flag = True
                break
        return flag 