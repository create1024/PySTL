"""仿C++ STL的模板库，兼顾C++和Python的语法风格。"""

from .adapters import Queue, Stack
from .deque import Deque
from .string import String
from .vector import Vector

__version__ = "1.0.0"

__all__ = ["Deque", "Queue", "Stack", "String", "Vector"]
