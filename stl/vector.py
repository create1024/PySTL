"""连续存储的向量容器。"""

from copy import deepcopy


class Vector:
    """向量类（连续存储，头部插入/删除为O(n)）"""

    __hash__ = None  # type: ignore[assignment]

    def __init__(self, length=0, default_value=0):
        """初始化向量：传入非负整数时按长度填充并深拷贝default_value；传入可迭代对象时用其元素初始化"""
        if isinstance(length, int):
            if length < 0:
                raise ValueError("length must be non-negative")
            self._arr = [deepcopy(default_value) for _ in range(length)]
        else:
            self._arr = list(length)

    def __copy__(self):
        """浅拷贝向量（复制底层列表，元素本身不复制）"""
        result = type(self).__new__(type(self))
        result._arr = self._arr.copy()
        return result

    def __deepcopy__(self, memo):
        """深拷贝向量（递归复制底层列表及所有元素）"""
        result = type(self).__new__(type(self))
        memo[id(self)] = result
        result._arr = deepcopy(self._arr, memo)
        return result

    def __len__(self):
        """返回向量元素个数"""
        return len(self._arr)

    def __iter__(self):
        """返回向量元素迭代器"""
        return iter(self._arr)

    def __contains__(self, value):
        """判断向量是否包含指定元素（支持 in 运算符）"""
        return value in self._arr

    def __reversed__(self):
        """返回反向迭代向量元素"""
        return reversed(self._arr)

    def __getitem__(self, index):
        """获取向量元素，切片返回Vector"""
        value = self._arr[index]
        if isinstance(index, slice):
            result = Vector()
            result.extend(value)
            return result
        return value

    def __setitem__(self, index, value):
        """设置向量元素，切片赋值遵循Python切片语义（可改变长度）"""
        self._arr[index] = value

    def __delitem__(self, index):
        """删除指定位置的元素或切片"""
        del self._arr[index]

    def __eq__(self, other):
        """比较向量内容是否相等"""
        if isinstance(other, Vector):
            return self._arr == other._arr
        return NotImplemented

    def __repr__(self):
        """返回向量的字符串表示"""
        return f"<{type(self).__name__} {self._arr}>"

    def push_back(self, value):
        """向向量末尾添加元素"""
        self._arr.append(value)

    def pop_back(self):
        """返回并删除向量末尾元素"""
        return self._arr.pop()

    def extend(self, iterable):
        """在末尾追加可迭代对象中的所有元素"""
        if iterable is self:
            iterable = self._arr
        self._arr.extend(iterable)

    def pop_front(self):
        """从头部弹出元素（O(n)）"""
        return self._arr.pop(0)

    def size(self):
        """返回向量元素个数"""
        return len(self)

    def empty(self):
        """判断向量是否为空"""
        return len(self) == 0

    def back(self):
        """返回向量末尾元素"""
        return self._arr[-1]

    def front(self):
        """返回向量首元素"""
        return self._arr[0]

    def clear(self):
        """清空向量"""
        self._arr.clear()

    def sort(self):
        """原地升序排序元素"""
        self._arr.sort()

    def reverse(self):
        """原地反转元素顺序"""
        self._arr.reverse()

    def insert(self, index, value):
        """在指定位置插入元素（遵循list.insert的位置规则）"""
        self._arr.insert(index, value)

    def index(self, value, start=0, end=None):
        """返回元素首次出现的下标，未找到抛ValueError"""
        if end is None:
            return self._arr.index(value, start)
        return self._arr.index(value, start, end)

    def erase(self, begin, end=None):
        """删除指定范围元素，省略end时删除begin处的单个元素"""
        if end is None:
            del self[begin]
        else:
            del self[slice(begin, end)]

    def find(self, value):
        """返回元素首次出现的迭代器，未找到返回end"""
        try:
            return self._arr.index(value)
        except ValueError:
            return len(self._arr)

    def at(self, index):
        """返回指定下标的元素（严格边界检查，不支持负下标，越界抛 IndexError）"""
        if index < 0 or index >= len(self._arr):
            raise IndexError("index out of range")
        return self._arr[index]

    def resize(self, length, value=0):
        """调整向量长度；变长时末尾新元素独立深拷贝 value，变短时截断"""
        if length < 0:
            raise ValueError("length must be non-negative")
        if length < len(self._arr):
            del self._arr[length:]
        elif length > len(self._arr):
            self._arr.extend(deepcopy(value) for _ in range(length - len(self._arr)))

    def swap(self, other):
        """原地交换两个向量的内容"""
        if type(other) is not type(self):
            raise TypeError(f"cannot swap {type(self).__name__} with {type(other).__name__}")
        self._arr, other._arr = other._arr, self._arr
