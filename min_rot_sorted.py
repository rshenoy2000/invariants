class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0 , len(nums)-1
        while (left < right):
            mid = left + (right - left) // 2
            if nums[mid] <= nums[right]:
                right = mid
            else:
                left = mid + 1
        return nums[left]

def main():
    print(Solution().findMin([3,4,5,1,2]))
    return
if __name__ == "__main__":
    main()