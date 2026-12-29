"""栈、队列、双端队列等容器的公共基类。"""

from copy import copy, deepcopy


class _ContainerBase:
    """栈、队列、双端队列等容器的公共基类"""

    __hash__ = None  # type: ignore[assignment]

    def __copy__(self):
        """浅拷贝容器（复制底层容器，元素本身不复制）"""
        result = type(self).__new__(type(self))
        result._data = copy(self._data)
        return result

    def __deepcopy__(self, memo):
        """深拷贝容器（递归复制底层容器及所有元素）"""
        result = type(self).__new__(type(self))
        memo[id(self)] = result
        result._data = deepcopy(self._data, memo)
        return result

    def __len__(self):
        """返回元素个数"""
        return len(self._data)

    def __iter__(self):
        """返回元素迭代器"""
        return iter(self._data)

    def __contains__(self, value):
        """判断容器中是否包含指定元素（支持 in 运算符）"""
        return value in self._data

    def __reversed__(self):
        """返回反向迭代元素"""
        return reversed(self._data)

    def __eq__(self, other):
        """比较同类型容器的内容是否相等"""
        if type(self) is type(other):
            return list(self._data) == list(other._data)
        return NotImplemented

    def __repr__(self):
        """返回容器的字符串表示"""
        return f"<{type(self).__name__} {list(self._data)}>"

    def size(self):
        """返回元素个数"""
        return len(self)

    def empty(self):
        """判断容器是否为空"""
        return len(self) == 0

    def clear(self):
        """清空容器"""
        self._data.clear()

    def at(self, index):
        """返回指定下标的元素（严格边界检查，不支持负下标，越界抛 IndexError）"""
        if index < 0 or index >= len(self._data):
            raise IndexError("index out of range")
        return self._data[index]

    def swap(self, other):
        """原地交换两个同类型容器的内容"""
        if type(other) is not type(self):
            raise TypeError(f"cannot swap {type(self).__name__} with {type(other).__name__}")
        self._data, other._data = other._data, self._data
