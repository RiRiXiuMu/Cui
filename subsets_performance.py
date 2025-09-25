"""
子集算法性能测试
"""
import time
import sys
from subsets_solution import subsets_backtrack, subsets_bitmask, subsets_iterative

def performance_test():
    """
    性能测试函数
    """
    # 测试不同大小的数组
    test_sizes = [5, 10, 15]
    
    print("子集算法性能测试")
    print("=" * 60)
    print(f"{'数组大小':<10} {'子集数量':<12} {'回溯法(ms)':<15} {'位运算法(ms)':<15} {'迭代法(ms)':<15}")
    print("-" * 60)
    
    for n in test_sizes:
        # 创建测试数组
        nums = list(range(1, n + 1))
        subset_count = 2 ** n
        
        # 测试回溯法
        start_time = time.perf_counter()
        result1 = subsets_backtrack(nums)
        time1 = (time.perf_counter() - start_time) * 1000  # 转换为毫秒
        
        # 测试位运算法
        start_time = time.perf_counter()
        result2 = subsets_bitmask(nums)
        time2 = (time.perf_counter() - start_time) * 1000
        
        # 测试迭代法
        start_time = time.perf_counter()
        result3 = subsets_iterative(nums)
        time3 = (time.perf_counter() - start_time) * 1000
        
        # 验证结果一致性
        assert len(result1) == len(result2) == len(result3) == subset_count
        
        print(f"{n:<10} {subset_count:<12} {time1:<15.3f} {time2:<15.3f} {time3:<15.3f}")
    
    print("-" * 60)
    print("测试说明：")
    print("1. 时间单位为毫秒(ms)")
    print("2. 所有算法生成的子集数量一致")
    print("3. 位运算法通常性能最好")


def memory_usage_test():
    """
    内存使用测试
    """
    print("\n\n内存使用分析")
    print("=" * 40)
    print("1. 回溯法：")
    print("   - 递归栈深度：O(n)")
    print("   - 额外空间：主要用于存储路径")
    print()
    print("2. 位运算法：")
    print("   - 无递归，空间复杂度最低")
    print("   - 额外空间：仅用于临时存储子集")
    print()
    print("3. 迭代法：")
    print("   - 无递归调用")
    print("   - 空间使用波动较大，中间过程可能占用更多内存")


if __name__ == "__main__":
    performance_test()
    memory_usage_test()