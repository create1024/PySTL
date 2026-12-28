"""非成员算法模块。"""

from bisect import bisect_left, bisect_right
from operator import gt, lt

from .string import String
from .vector import Vector


def _raw_list(container):
    """返回底层可变 list（Vector._arr 或 String._data._arr），否则原样返回"""
    if isinstance(container, String):
        return container._data._arr
    if isinstance(container, Vector):
        return container._arr
    return container


def _invalidate_cache(container):
    """原地修改 String 后使其字符串缓存失效"""
    if isinstance(container, String):
        container._str_cache = None


def upper_bound(container, value):
    """返回第一个大于 value 的元素下标，未找到返回 len(container)（要求容器已按升序排序）"""
    arr = _raw_list(container)
    return bisect_right(arr, value)


def lower_bound(container, value):
    """返回第一个大于等于 value 的元素下标，未找到返回 len(container)（要求容器已按升序排序）"""
    arr = _raw_list(container)
    return bisect_left(arr, value)


def equal_range(container, value):
    """返回所有等于 value 的元素下标范围 (begin, end)（要求容器已按升序排序）"""
    arr = _raw_list(container)
    return bisect_left(arr, value), bisect_right(arr, value)


def _permute(container, cmp):
    """按比较函数 cmp 原地推进一个字典序排列（cmp 为 lt 即 next，gt 即 prev）"""
    arr = _raw_list(container)
    n = len(arr)
    i = n - 2
    while i >= 0 and not cmp(arr[i], arr[i + 1]):
        i -= 1
    if i < 0:
        arr.reverse()
        _invalidate_cache(container)
        return False
    j = n - 1
    while not cmp(arr[i], arr[j]):
        j -= 1
    arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1:] = arr[i + 1:][::-1]
    _invalidate_cache(container)
    return True


def next_permutation(container):
    """原地生成字典序下一个排列；若已是最大排列则重置为最小排列并返回 False，否则返回 True"""
    return _permute(container, lt)


def prev_permutation(container):
    """原地生成字典序上一个排列；若已是最小排列则重置为最大排列并返回 False，否则返回 True"""
    return _permute(container, gt)


def count(container, value):
    """返回元素 value 出现的次数（String/str 按单字符计数，非单字符目标返回 0）"""
    if isinstance(container, (String, str)):
        if isinstance(value, String):
            value = str(value)
        if not isinstance(value, str) or len(value) != 1:
            return 0
        text = str(container) if isinstance(container, String) else container
        return text.count(value)
    if hasattr(container, "count"):
        return container.count(value)
    return sum(1 for item in container if item == value)
