"""
子集问题解决方案

问题定义：
给定一个集合，求出它的所有可能子集（幂集）。
例如集合 [1,2,3]，需要生成所有 2^3=8 个子集。

实现方法：
1. 回溯法
2. 位运算法
3. 迭代法
"""

def subsets_backtrack(nums):
    """
    方法1：回溯法
    
    核心思想：
    - 每个元素都有"包含"或"不包含"两种选择
    - 通过递归实现深度优先搜索
    - 使用path记录当前路径，res记录所有结果
    
    Args:
        nums: 输入数组
    
    Returns:
        所有子集的列表
    """
    res = []
    
    def backtrack(index, path):
        # 将当前路径加入结果（每个节点都要加入）
        res.append(path[:])  # 使用path[:]创建副本
        
        # 从index开始遍历，避免重复
        for i in range(index, len(nums)):
            # 选择
            path.append(nums[i])
            # 递归
            backtrack(i + 1, path)
            # 撤销选择（回溯）
            path.pop()
    
    backtrack(0, [])
    return res


def subsets_bitmask(nums):
    """
    方法2：位运算法
    
    核心思想：
    - 使用二进制位表示元素的选取状态
    - n个元素共有2^n个子集，对应0到2^n-1的二进制数
    - 第i位为1表示选择第i个元素，为0表示不选择
    
    Args:
        nums: 输入数组
    
    Returns:
        所有子集的列表
    """
    n = len(nums)
    res = []
    
    # 遍历 0 到 2^n - 1 的所有数字
    for i in range(2**n):
        subset = []
        # 检查每一位
        for j in range(n):
            # 如果第j位是1，则选择nums[j]
            if i & (1 << j):
                subset.append(nums[j])
        res.append(subset)
    
    return res


def subsets_iterative(nums):
    """
    方法3：迭代法
    
    核心思想：
    - 从空集开始，逐个添加元素
    - 每添加一个元素，将现有所有子集分为两类：
      1. 不包含该元素的子集（已存在）
      2. 包含该元素的子集（在已存在子集基础上添加该元素）
    
    Args:
        nums: 输入数组
    
    Returns:
        所有子集的列表
    """
    res = [[]]
    
    for num in nums:
        # 对于每个新元素，将现有子集复制并添加该元素
        new_subsets = []
        for subset in res:
            new_subsets.append(subset + [num])
        res.extend(new_subsets)
    
    return res


def subsets_with_dup(nums):
    """
    子集问题扩展：处理包含重复元素的数组
    
    核心思想：
    - 先排序，使相同元素相邻
    - 在每一层递归中，跳过重复元素
    
    Args:
        nums: 可能包含重复元素的输入数组
    
    Returns:
        所有不重复的子集
    """
    nums.sort()  # 先排序
    res = []
    
    def backtrack(index, path):
        res.append(path[:])
        
        for i in range(index, len(nums)):
            # 跳过重复元素（i > index很重要，保证第一个元素可以被选择）
            if i > index and nums[i] == nums[i-1]:
                continue
            
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return res


def subsets_size_k(nums, k):
    """
    子集问题扩展：只生成大小为k的子集
    
    Args:
        nums: 输入数组
        k: 子集大小
    
    Returns:
        所有大小为k的子集
    """
    res = []
    
    def backtrack(index, path):
        # 如果路径长度等于k，添加到结果中
        if len(path) == k:
            res.append(path[:])
            return
        
        # 剪枝：如果剩余元素不够填满k个，直接返回
        if len(path) + (len(nums) - index) < k:
            return
        
        for i in range(index, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return res


# 测试代码
if __name__ == "__main__":
    # 测试基本子集问题
    test_nums = [1, 2, 3]
    print("输入数组:", test_nums)
    print()
    
    print("方法1 - 回溯法:")
    result1 = subsets_backtrack(test_nums)
    print(result1)
    print(f"子集数量: {len(result1)}")
    print()
    
    print("方法2 - 位运算法:")
    result2 = subsets_bitmask(test_nums)
    print(result2)
    print(f"子集数量: {len(result2)}")
    print()
    
    print("方法3 - 迭代法:")
    result3 = subsets_iterative(test_nums)
    print(result3)
    print(f"子集数量: {len(result3)}")
    print()
    
    # 测试包含重复元素的子集
    test_dup_nums = [1, 2, 2]
    print("输入数组(含重复):", test_dup_nums)
    print("去重子集:")
    result4 = subsets_with_dup(test_dup_nums)
    print(result4)
    print(f"子集数量: {len(result4)}")
    print()
    
    # 测试固定大小的子集
    print("输入数组:", test_nums)
    print("大小为2的子集:")
    result5 = subsets_size_k(test_nums, 2)
    print(result5)
    print(f"子集数量: {len(result5)}")