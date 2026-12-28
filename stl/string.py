"""字符串容器。"""

from copy import copy, deepcopy
from functools import total_ordering

from .vector import Vector


@total_ordering
class String:
    """字符串类（复用Vector存储字符）"""

    def __init__(self, value=""):
        """初始化字符串"""
        self._data = Vector()
        self._str_cache = None
        self.append(value)

    def __copy__(self):
        """浅拷贝字符串（独立底层字符向量，重置字符串缓存）"""
        result = type(self).__new__(type(self))
        result._data = copy(self._data)
        result._str_cache = None
        return result

    def __deepcopy__(self, memo):
        """深拷贝字符串（深拷贝底层字符向量并保留有效缓存）"""
        result = type(self).__new__(type(self))
        memo[id(self)] = result
        result._data = deepcopy(self._data, memo)
        result._str_cache = self._str_cache
        return result

    def __len__(self):
        """返回字符串长度"""
        return len(self._data)

    def __iter__(self):
        """返回字符迭代器"""
        return iter(self._data)

    def __reversed__(self):
        """反向迭代字符串中的字符"""
        return reversed(self._data)

    def __getitem__(self, index):
        """获取字符或切片子串，切片返回String"""
        value = self._data[index]
        if isinstance(index, slice):
            result = String()
            result._data.extend(value)
            return result
        return value

    def __setitem__(self, index, value):
        """修改指定位置或切片；切片赋值遵循Python切片语义（可改变长度）"""
        value = self._to_str(value)
        if not isinstance(index, slice) and len(value) != 1:
            raise ValueError("value must be a single character")
        self._str_cache = None
        self._data[index] = value

    def __delitem__(self, index):
        """删除指定位置或切片的字符"""
        self._str_cache = None
        del self._data[index]

    def __str__(self):
        """转换为Python字符串"""
        return self._joined()

    def __repr__(self):
        """返回字符串对象的字符串表示"""
        return f"{type(self).__name__}({str(self)!r})"

    def __eq__(self, other):
        """比较字符串内容是否相等"""
        if isinstance(other, String):
            return self._data == other._data
        if isinstance(other, str):
            return self._joined() == other
        return NotImplemented

    def __lt__(self, other):
        """比较字典序是否小于 other（支持 String 或 str）"""
        if isinstance(other, String):
            return self._joined() < other._joined()
        if isinstance(other, str):
            return self._joined() < other
        return NotImplemented

    def __contains__(self, value):
        """判断字符串是否包含指定内容"""
        return self._to_str(value) in self._joined()

    def __add__(self, other):
        """拼接字符串并返回新String"""
        if isinstance(other, (String, str)):
            return String(str(self) + self._to_str(other))
        return NotImplemented

    def __radd__(self, other):
        """支持Python字符串在前拼接"""
        if isinstance(other, (String, str)):
            return String(self._to_str(other) + str(self))
        return NotImplemented

    def __iadd__(self, other):
        """原地拼接字符串"""
        self.append(other)
        return self

    @staticmethod
    def _to_str(value):
        """将String或Python字符串统一转换为str"""
        if isinstance(value, str):
            return value
        if isinstance(value, String):
            return str(value)
        raise TypeError("value must be String or str")

    def _joined(self):
        """返回完整字符串，首次拼接后缓存，内容修改时自动失效"""
        if self._str_cache is None:
            self._str_cache = "".join(self._data)
        return self._str_cache

    def size(self):
        """返回字符串长度"""
        return len(self)

    def empty(self):
        """判断字符串是否为空"""
        return len(self) == 0

    def front(self):
        """返回首字符"""
        return self._data.front()

    def back(self):
        """返回尾字符"""
        return self._data.back()

    def clear(self):
        """清空字符串"""
        self._str_cache = None
        self._data.clear()

    def push_back(self, value):
        """向末尾添加单个字符"""
        value = self._to_str(value)
        if len(value) != 1:
            raise ValueError("value must be a single character")
        self._str_cache = None
        self._data.push_back(value)

    def pop_back(self):
        """返回并删除末尾字符"""
        self._str_cache = None
        return self._data.pop_back()

    def append(self, value):
        """在末尾追加字符串（C++ string::append语义，可追加多个字符）"""
        value = self._to_str(value)
        self._str_cache = None
        self._data.extend(value)

    def insert(self, index, value):
        """在指定位置插入字符串，位置规则遵循Python切片插入语义"""
        value = self._to_str(value)
        self._str_cache = None
        self._data[index:index] = value

    def erase(self, begin, end=None):
        """删除指定范围字符，省略end时删除begin处的单个元素"""
        if end is None:
            del self[begin]
        else:
            del self[slice(begin, end)]

    def sort(self):
        """原地对字符按字典序排序"""
        self._str_cache = None
        self._data.sort()

    def reverse(self):
        """原地反转字符顺序"""
        self._str_cache = None
        self._data.reverse()

    def substr(self, pos=0, count=None):
        """返回从pos开始的count个字符；负pos从末尾计算，越界pos按切片截断，负count返回空串"""
        s = self._joined()
        n = len(s)
        start = pos if pos >= 0 else max(n + pos, 0)
        start = min(start, n)
        end = None if count is None else start + max(count, 0)
        return String(s[start:end])

    def find(self, value, pos=0):
        """从pos开始查找子串，未找到返回-1"""
        return self._joined().find(self._to_str(value), pos)

    def index(self, value, start=0, end=None):
        """返回子串首次出现的下标，未找到抛ValueError"""
        return self._joined().index(self._to_str(value), start, end)

    def at(self, index):
        """返回指定下标的字符（严格边界检查，不支持负下标，越界抛 IndexError）"""
        return self._data.at(index)

    def resize(self, length, value="\x00"):
        """调整字符串长度；变长时填充单个字符 value（默认 '\\0'，同 C++），变短时截断"""
        if length < 0:
            raise ValueError("length must be non-negative")
        value = self._to_str(value)
        if len(value) != 1:
            raise ValueError("value must be a single character")
        self._str_cache = None
        self._data.resize(length, value)

    def swap(self, other):
        """原地交换两个字符串的内容"""
        if type(other) is not type(self):
            raise TypeError(f"cannot swap {type(self).__name__} with {type(other).__name__}")
        self._data, other._data = other._data, self._data
        self._str_cache, other._str_cache = other._str_cache, self._str_cache
