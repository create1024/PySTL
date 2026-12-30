"""栈、队列等容器适配器。"""

import heapq
from collections import deque
from copy import deepcopy

from ._base import _ContainerBase


class _ReverseKey:
    """反转优先级键的大小比较（配合小顶堆 heapq 实现大顶堆语义）"""

    __slots__ = ("value",)

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        if isinstance(other, _ReverseKey):
            return self.value == other.value
        return NotImplemented

    def __lt__(self, other):
        return other.value < self.value


class Stack(_ContainerBase):
    """栈类（底层使用collections.deque，与C++ STL默认底层容器一致）"""

    def __init__(self, iterable=()):
        """初始化栈，可用可迭代对象的元素填充（末尾元素位于栈顶）"""
        self._data = deque(iterable)

    def push(self, value):
        """入栈"""
        self._data.append(value)

    def pop(self):
        """出栈并返回栈顶元素"""
        return self._data.pop()

    def top(self):
        """返回栈顶元素（不删除）"""
        return self._data[-1]

class Queue(_ContainerBase):
    """队列类（底层使用collections.deque保证O(1)出入队）"""

    def __init__(self, iterable=()):
        """初始化队列，可用可迭代对象的元素填充（首元素位于队头）"""
        self._data = deque(iterable)

    def push(self, value):
        """入队"""
        self._data.append(value)

    def pop(self):
        """出队并返回队头元素"""
        return self._data.popleft()

    def front(self):
        """返回队头元素（不删除）"""
        return self._data[0]

    def back(self):
        """返回队尾元素（不删除）"""
        return self._data[-1]


class PriorityQueue:
    """优先级队列类（底层基于heapq，默认大顶堆，与C++默认priority_queue一致）"""

    __hash__ = None  # type: ignore[assignment]

    def __init__(self, iterable=(), reverse=False, key=None):
        """初始化优先级队列

        reverse=False（默认）为大顶堆，top()/pop() 取优先级最大者；
        reverse=True 为小顶堆，取优先级最小者；
        key 指定优先级提取函数（默认取元素本身），同优先级元素按入队先后出队。
        """
        self._reverse = bool(reverse)
        self._key = key
        self._seq = 0
        self._data = [self._make_entry(value) for value in iterable]
        heapq.heapify(self._data)

    def _make_entry(self, value):
        """构造堆内条目 (排序键, 入队序号, 原始值)，同键时按序号决胜而不比较原始值"""
        priority = self._key(value) if self._key is not None else value
        if not self._reverse:
            priority = _ReverseKey(priority)
        entry = (priority, self._seq, value)
        self._seq += 1
        return entry

    def push(self, value):
        """将元素按优先级入队"""
        heapq.heappush(self._data, self._make_entry(value))

    def pop(self):
        """返回并移除堆顶（优先级最高）的元素，空队列抛 IndexError"""
        return heapq.heappop(self._data)[2]

    def top(self):
        """返回堆顶（优先级最高）元素但不移除，空队列抛 IndexError"""
        return self._data[0][2]

    def __len__(self):
        """返回元素个数"""
        return len(self._data)

    def __iter__(self):
        """按优先级从高到低迭代所有元素（不修改原队列）"""
        data = self._data.copy()
        while data:
            yield heapq.heappop(data)[2]

    def __reversed__(self):
        """按优先级从低到高迭代所有元素（不修改原队列）"""
        return iter(reversed(list(self)))

    def __contains__(self, value):
        """判断队列中是否包含指定元素（支持 in 运算符）"""
        return any(entry[2] == value for entry in self._data)

    def __eq__(self, other):
        """按优先级顺序比较两个优先级队列的内容是否相等（不受入队先后影响）"""
        if type(other) is type(self):
            return list(self) == list(other)
        return NotImplemented

    def __repr__(self):
        """返回队列的字符串表示（元素按优先级从高到低排列）"""
        return f"<{type(self).__name__} {list(self)}>"

    def __copy__(self):
        """浅拷贝队列（复制底层堆，元素本身不复制，保留排序设置）"""
        result = type(self).__new__(type(self))
        result._data = self._data.copy()
        result._reverse = self._reverse
        result._key = self._key
        result._seq = self._seq
        return result

    def __deepcopy__(self, memo):
        """深拷贝队列（递归复制堆中元素并保留排序设置）"""
        result = type(self).__new__(type(self))
        memo[id(self)] = result
        result._data = deepcopy(self._data, memo)
        result._reverse = self._reverse
        result._key = deepcopy(self._key, memo)
        result._seq = self._seq
        return result

    def size(self):
        """返回元素个数"""
        return len(self)

    def empty(self):
        """判断队列是否为空"""
        return len(self._data) == 0

    def clear(self):
        """清空队列"""
        self._data.clear()
        self._seq = 0

    def swap(self, other):
        """原地交换两个优先级队列的内容及排序设置"""
        if type(other) is not type(self):
            raise TypeError(f"cannot swap {type(self).__name__} with {type(other).__name__}")
        self._data, other._data = other._data, self._data
        self._reverse, other._reverse = other._reverse, self._reverse
        self._key, other._key = other._key, self._key
        self._seq, other._seq = other._seq, self._seq
