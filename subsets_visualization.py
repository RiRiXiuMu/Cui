"""
子集生成过程可视化演示
"""

def subsets_backtrack_verbose(nums):
    """
    带详细过程输出的回溯法
    """
    print(f"生成数组 {nums} 的所有子集（回溯法）:")
    print("=" * 50)
    
    res = []
    steps = 0
    
    def backtrack(index, path):
        nonlocal steps
        steps += 1
        
        # 显示当前状态
        print(f"步骤 {steps}: 到达索引 {index}, 当前路径 {path}")
        
        # 将当前路径加入结果
        res.append(path[:])
        print(f"  >> 添加子集: {path}")
        
        # 遍历后续元素
        for i in range(index, len(nums)):
            print(f"  >> 尝试添加元素 {nums[i]}")
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
            print(f"  >> 回溯后路径: {path}")
        
        print(f"步骤 {steps}: 离开索引 {index}")
    
    backtrack(0, [])
    print("=" * 50)
    print(f"总共执行了 {steps} 个步骤")
    return res


def subsets_bitmask_verbose(nums):
    """
    带详细过程输出的位运算法
    """
    print(f"\n生成数组 {nums} 的所有子集（位运算法）:")
    print("=" * 50)
    
    n = len(nums)
    res = []
    
    print(f"数组长度: {n}, 共有 2^{n} = {2**n} 个子集")
    print()
    
    for i in range(2**n):
        subset = []
        binary_repr = format(i, f'0{n}b')  # 格式化为n位二进制
        print(f"数字 {i:2d} 的 {n} 位二进制表示: {binary_repr}")
        
        for j in range(n):
            if binary_repr[j] == '1':
                subset.append(nums[j])
                print(f"  >> 第{j}位为1，添加元素 {nums[j]}")
        
        res.append(subset)
        print(f"  >> 生成子集: {subset}")
        print()
    
    return res


def subsets_iterative_verbose(nums):
    """
    带详细过程输出的迭代法
    """
    print(f"生成数组 {nums} 的所有子集（迭代法）:")
    print("=" * 50)
    
    res = [[]]
    print(f"初始子集: {res}")
    
    for num in nums:
        print(f"\n处理元素 {num}:")
        new_subsets = []
        for subset in res:
            new_subset = subset + [num]
            new_subsets.append(new_subset)
            print(f"  {subset} + [{num}] = {new_subset}")
        
        res.extend(new_subsets)
        print(f"更新后子集: {res}")
    
    return res


if __name__ == "__main__":
    # 演示小数组以避免输出过多
    test_nums = [1, 2, 3]
    
    # 回溯法演示
    result1 = subsets_backtrack_verbose(test_nums)
    print(f"最终结果: {result1}")
    
    # 位运算法演示
    result2 = subsets_bitmask_verbose(test_nums)
    print(f"最终结果: {result2}")
    
    # 迭代法演示
    result3 = subsets_iterative_verbose([1, 2])
    print(f"最终结果: {result3}")