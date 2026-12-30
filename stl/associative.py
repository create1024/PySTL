"""关联容器模块。"""

from copy import copy, deepcopy


class Set:
    """集合类（基于 Python set，平均 O(1) 插入、删除和查找，元素唯一）"""

    __hash__ = None  # type: ignore[assignment]

    def __init__(self, iterable=()):
        """初始化集合，自动去重，可用可迭代对象的元素填充"""
        self._data = set(iterable)

    def __len__(self):
        """返回元素个数"""
        return len(self._data)

    def __iter__(self):
        """迭代集合中的元素（顺序为哈希顺序，不保证有序）"""
        return iter(self._data)

    def __contains__(self, value):
        """判断集合是否包含指定元素（支持 in 运算符）"""
        return value in self._data

    def __eq__(self, other):
        """比较集合内容是否相等（与顺序无关，支持与内置 set/frozenset 比较）"""
        if isinstance(other, Set):
            return self._data == other._data
        if isinstance(other, (set, frozenset)):
            return self._data == other
        return NotImplemented

    def __repr__(self):
        """返回集合的字符串表示"""
        return f"<{type(self).__name__} {self._data!r}>"

    def __copy__(self):
        """浅拷贝集合（复制底层 set，元素本身不复制）"""
        result = type(self).__new__(type(self))
        result._data = copy(self._data)
        return result

    def __deepcopy__(self, memo):
        """深拷贝集合（递归复制元素，要求复制后的元素仍可哈希）"""
        result = type(self).__new__(type(self))
        memo[id(self)] = result
        result._data = deepcopy(self._data, memo)
        return result

    def size(self):
        """返回元素个数"""
        return len(self._data)

    def empty(self):
        """判断集合是否为空"""
        return len(self._data) == 0

    def clear(self):
        """清空集合"""
        self._data.clear()

    def swap(self, other):
        """原地交换两个集合的内容"""
        if type(other) is not type(self):
            raise TypeError(f"cannot swap {type(self).__name__} with {type(other).__name__}")
        self._data, other._data = other._data, self._data

    def insert(self, value):
        """插入单个元素（可以是元组等可哈希对象）；新插入返回 True，已存在返回 False"""
        if value in self._data:
            return False
        self._data.add(value)
        return True

    def extend(self, iterable):
        """插入可迭代对象中的所有元素（自动忽略重复元素）"""
        self._data.update(iterable)

    def erase(self, value):
        """删除指定元素；删除成功返回 True，元素不存在返回 False（不抛异常，对应 C++ erase）"""
        if value in self._data:
            self._data.remove(value)
            return True
        return False

    def remove(self, value):
        """删除指定元素，元素不存在时抛 KeyError（对应 Python set.remove）"""
        self._data.remove(value)

    def pop(self):
        """移除并返回任意一个元素，空集合抛 KeyError"""
        return self._data.pop()

    def count(self, value):
        """返回元素出现次数（集合中只可能为 0 或 1，兼容 algorithm.count）"""
        return 1 if value in self._data else 0

    def union(self, other):
        """返回并集 Set（other 可为任意可迭代对象）"""
        return type(self)(self._data.union(other))

    def intersection(self, other):
        """返回交集 Set（other 可为任意可迭代对象）"""
        return type(self)(self._data.intersection(other))

    def difference(self, other):
        """返回差集 Set：属于 self 但不属于 other 的元素（other 可为任意可迭代对象）"""
        return type(self)(self._data.difference(other))

    def symmetric_difference(self, other):
        """返回对称差集 Set：只属于其中一个集合的元素（other 可为任意可迭代对象）"""
        return type(self)(self._data.symmetric_difference(other))

    def issubset(self, other):
        """判断是否为 other 的子集（other 可为任意可迭代对象）"""
        return self._data.issubset(other)

    def issuperset(self, other):
        """判断是否为 other 的超集（other 可为任意可迭代对象）"""
        return self._data.issuperset(other)

    def isdisjoint(self, other):
        """判断与 other 是否没有共同元素"""
        return self._data.isdisjoint(other)

    @staticmethod
    def _unwrap(other):
        """提取可参与集合运算的内置 set，非 Set/set/frozenset 返回 NotImplemented"""
        if isinstance(other, Set):
            return other._data
        if isinstance(other, (set, frozenset)):
            return other
        return NotImplemented

    def __or__(self, other):
        """并集运算符 |（返回 Set）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return type(self)(self._data | other_data)

    def __and__(self, other):
        """交集运算符 &（返回 Set）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return type(self)(self._data & other_data)

    def __sub__(self, other):
        """差集运算符 -（返回 Set）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return type(self)(self._data - other_data)

    def __xor__(self, other):
        """对称差集运算符 ^（返回 Set）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return type(self)(self._data ^ other_data)

    def __le__(self, other):
        """子集判断运算符 <=（支持 Set、set、frozenset）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return self._data <= other_data

    def __lt__(self, other):
        """真子集判断运算符 <（支持 Set、set、frozenset）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return self._data < other_data

    def __ge__(self, other):
        """超集判断运算符 >=（支持 Set、set、frozenset）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return self._data >= other_data

    def __gt__(self, other):
        """真超集判断运算符 >（支持 Set、set、frozenset）"""
        other_data = self._unwrap(other)
        if other_data is NotImplemented:
            return NotImplemented
        return self._data > other_data
