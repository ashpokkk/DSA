"""
Given a sorted array of integers nums, find the first and last position
of a target value. Return [-1, -1] if the target is not present.
"""


class solution:
    def __init__(self, nums, target):
        self.nums = nums
        self.target = target
        self.result = self.searchRange(nums, target)
        print(self.result)

    def searchRange(self, nums, target):
        first = self.findBoundary(nums, target, True)
        if first == -1:
            return [-1, -1]

        last = self.findBoundary(nums, target, False)
        return [first, last]

    def findBoundary(self, nums, target, findFirst):
        low = 0
        high = len(nums) - 1
        boundary = -1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                boundary = mid
                if findFirst:
                    high = mid - 1
                else:
                    low = mid + 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

        return boundary


def main():
    nums = [2, 2, 3, 4, 4, 4, 5, 6, 6, 7, 8]
    target = int(input("Enter your target number: "))
    solution(nums, target)


if __name__ == "__main__":
    main()

