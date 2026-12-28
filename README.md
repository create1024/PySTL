# PySTL

仿 C++ STL 的 Python 容器与算法库，兼顾 C++ 和 Python 的语法风格。

零第三方依赖，要求 Python >= 3.8。

## 特性

- **C++ STL 风格接口**：提供 `push_back` / `pop_back`、`front` / `back`、`size` / `empty`、`at`、`clear`、`swap`、`resize`、`erase`、`substr` 等方法。
- **Python 原生体验**：支持 `len()`、`in`、`for` 迭代、`reversed()`、切片、切片赋值、`==` 比较、`copy()` / `deepcopy()`，以及 `repr()` 友好输出。
- **严格的边界检查**：`at(index)` 不支持负下标，越界抛出 `IndexError`（与 Python 原生负索引区分开）。
- **配套非成员算法**：`stl.algorithm` 提供 `lower_bound`、`upper_bound`、`equal_range`、`next_permutation`、`prev_permutation`、`count`。

## 容器总览

| 类 | 导入方式 | 底层实现 | 说明 |
| --- | --- | --- | --- |
| `Vector` | `from stl import Vector` | `list` | 连续存储向量，支持切片返回 `Vector`；头部插入/删除为 O(n) |
| `String` | `from stl import String` | `Vector`（字符序列） | 可变字符串，支持与 `str` 混合比较、拼接，内置拼接结果缓存 |
| `Deque` | `from stl import Deque` | `collections.deque` | 双端队列，双端插入/删除均为 O(1) |
| `Stack` | `from stl import Stack` | `collections.deque` | 栈适配器，提供 `push` / `pop` / `top` |
| `Queue` | `from stl import Queue` | `collections.deque` | 队列适配器，提供 `push` / `pop` / `front` / `back` |

> 所有容器均支持公共方法：`size()`、`empty()`、`clear()`、`at(index)`、`swap(other)` 以及 `len()`、`in`、迭代、`reversed()`、`==`。
>
> 关联容器（`stl/associative.py`）目前仅为占位模块，尚未实现。

## 安装

克隆仓库后，在项目根目录执行（开发模式安装）：

```bash
pip install -e .
```

或者不安装，直接在项目根目录下运行 Python（`import stl` 会直接找到当前目录的 `stl` 包）。

## 快速上手

### Vector

```python
from stl import Vector

v = Vector([3, 1, 2])        # 也可 Vector(3, 0) 创建长度为 3、填充 0 的向量
v.push_back(4)
v.sort()
print(list(v))               # [1, 2, 3, 4]
print(v.front(), v.back())   # 1 4
print(v.at(0))               # 1（v.at(-1) 会抛 IndexError）

sub = v[1:3]                 # 切片返回新的 Vector
print(type(sub).__name__, list(sub))  # Vector [2, 3]

v.erase(0)                   # 删除下标 0 处的元素
v.resize(5, 9)               # 调整长度并用 9 填充新增位置
print(list(v))               # [2, 3, 4, 9, 9]
```

### String

```python
from stl import String

s = String("hello")
s += " world"
s.push_back("!")             # push_back 只能追加单个字符
s.append("!!")               # append 可追加多个字符

print(str(s))                # hello world!!!
print(s.find("world"))       # 6
print(s.substr(0, 5))        # hello（substr 返回 String）
print(s[6:11])               # world（切片返回 String）
print(s == "hello world!!!") # True（支持与 str 直接比较）

s[0] = "H"
print(s.front(), s.back())   # H !
```

### Stack / Queue / Deque

```python
from stl import Stack, Queue, Deque

st = Stack([1, 2])
st.push(3)
print(st.top(), st.pop(), st.pop())  # 3 3 2

q = Queue()
q.push("a")
q.push("b")
print(q.front(), q.pop())            # a a

d = Deque([2, 3])
d.push_front(1)
d.push_back(4)
print(d.front(), d.back(), list(d))  # 1 4 [1, 2, 3, 4]
```

### 非成员算法（`stl.algorithm`）

```python
from stl import Vector, String, algorithm

v = Vector([1, 1, 2, 3])
print(algorithm.lower_bound(v, 1))   # 0（第一个 >= 1 的下标）
print(algorithm.upper_bound(v, 1))   # 2（第一个 > 1 的下标）
print(algorithm.equal_range(v, 1))   # (0, 2)
print(algorithm.count(v, 1))         # 2

p = Vector([1, 2, 3])
print(algorithm.next_permutation(p), list(p))  # True [1, 3, 2]

# 同样支持 Python 原生 list / str，以及 String
s = String("abc")
print(algorithm.next_permutation(s), str(s))   # True acb
print(algorithm.count("banana", "a"))          # 3
```

> 注意：`lower_bound` / `upper_bound` / `equal_range` 返回的是**整数下标（或下标区间元组）**，不是迭代器；使用前请确保容器已按升序排序。

## 运行测试

使用标准库 `unittest` 即可运行全部测试（无需安装 pytest）：

```bash
python -m unittest discover -v
```

## 项目结构

```text
PySTL/
├── pyproject.toml        # 打包配置（包名 pystl，导入包名 stl）
├── README.md
├── stl/
│   ├── __init__.py       # 导出 Vector, Stack, Queue, Deque, String
│   ├── _base.py          # 公共基类 _ContainerBase
│   ├── vector.py         # Vector
│   ├── string.py         # String
│   ├── deque.py          # Deque
│   ├── adapters.py       # Stack, Queue
│   ├── algorithm.py      # 非成员算法
│   └── associative.py    # 关联容器（规划中，暂未实现）
└── tests/
    └── test_stl.py       # 单元测试
```
