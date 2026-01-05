class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0 , len(nums) - 1

        while (left < right):
            mid = left + (right - left)//2
            # [left, mid] can be sorted, not sorted
            # [mid+1, right] can be sorted, not sorted
            # if interval is sorted and item is within it, you can discard the other interval
            # if interval is not sorted, then the other interval is sorted
            # but both can be sorted

            #is interval sorted
            if (nums[left] <= nums[mid]):
                if (target >= nums[left] and target <=nums[mid]):
                    right = mid
                else:
                    left = mid + 1
            else:
                if (target >= nums[mid+1] and target <=nums[right]):
                    left = mid + 1
                else:
                    right = mid
        if (nums[left] == target):
            return left
        return -1
    
def main():
    print(Solution().search([3,4,5,1,2],7))
    return
if __name__ == "__main__":
    main()