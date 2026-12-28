"""栈、队列等容器适配器。"""

from collections import deque

from ._base import _ContainerBase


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
