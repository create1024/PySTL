"""双端队列容器。"""

from collections import deque
from copy import deepcopy

from ._base import _ContainerBase


class Deque(_ContainerBase):
    """双端队列类（底层使用collections.deque保证O(1)双端操作）"""

    def __init__(self, iterable=()):
        """初始化双端队列，可用可迭代对象的元素填充"""
        self._data = deque(iterable)

    def resize(self, length, value=0):
        """调整双端队列长度；变长时末尾新元素独立深拷贝 value，变短时从尾部截断"""
        if length < 0:
            raise ValueError("length must be non-negative")
        while len(self._data) > length:
            self._data.pop()
        for _ in range(length - len(self._data)):
            self._data.append(deepcopy(value))

    def push_back(self, value):
        """从尾部入队"""
        self._data.append(value)

    def pop_back(self):
        """从尾部出队并返回元素"""
        return self._data.pop()

    def push_front(self, value):
        """从头部入队"""
        self._data.appendleft(value)

    def pop_front(self):
        """从头部出队并返回元素"""
        return self._data.popleft()

    def front(self):
        """返回队头元素（不删除）"""
        return self._data[0]

    def back(self):
        """返回队尾元素（不删除）"""
        return self._data[-1]
