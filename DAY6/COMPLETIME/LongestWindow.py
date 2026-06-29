# LongestUniqueSubstring
def longestWindow(nums,k):
    left = 0 
    right = 0
    maxlen = 0
    for rigth in range (len(nums)):
        while nums[right]-nums[left]>k:
            left+=1
        maxlen=max(maxlen,right-left+1)


    return maxlen
        

# driver code
nums = [1,3,7,9]
k =4
print(longestWindow(nums,k))