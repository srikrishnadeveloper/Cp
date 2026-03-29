class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val= val
        self.left = left
        self.right = right

def buildmaxtree(nums):
    if not nums:
        return None
    
    max_val = max(nums)
    index = nums.index(max_val)

    root = TreeNode(max_val)
    root.left = buildmaxtree(nums[:index])
    root.right = buildmaxtree(nums[index+1:])

    return root

nums  = [3,4,1,5,2,6]
root = buildmaxtree(nums)
print("Root:",root.val)



# class TreeNode:
#     def __init__(self,val=0,left=None,right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# def buildmaxtree(nums):
#     if not nums:
#         return None
    
#     max_val = max(nums)
#     index = nums.index(max_val)

#     root = TreeNode(max_val)

#     root.left = buildmaxtree(nums[:index])
#     root.right = buildmaxtree(nums[index+1:])

#     return root

# nums = [3, 2, 1, 6, 0, 5]
# root = buildmaxtree(nums)
# print("root value",root.val)