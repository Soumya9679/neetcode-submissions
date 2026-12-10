class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f_map = {}
        for num in nums:
            f_map[num] = f_map.get(num, 0) + 1
        res = []
        while k > 0:
            max_value = 0
            max_key = None
            for key, value in f_map.items():
                if value > max_value:
                    max_value = value
                    max_key = key
            res.append(max_key)
            if max_key is not None:
                del f_map[max_key]
            k -= 1
        return res