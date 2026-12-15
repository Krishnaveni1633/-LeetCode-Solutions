class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        # Step 1: Create an empty dictionary
        frequency = {}

        # Step 2: Count the frequency of each number
        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1

        # Step 3: Sort numbers based on their frequency
        sorted_nums = sorted(
            frequency.keys(),
            key=lambda num: frequency[num],
            reverse=True
        )

        # Step 4: Return the first k numbers
        return sorted_nums[:k]
