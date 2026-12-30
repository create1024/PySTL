"""仿C++ STL的模板库，兼顾C++和Python的语法风格。"""

from .adapters import PriorityQueue, Queue, Stack
from .associative import Set
from .deque import Deque
from .string import String
from .vector import Vector

__version__ = "1.1"

__all__ = ["Deque", "PriorityQueue", "Queue", "Set", "Stack", "String", "Vector"]
