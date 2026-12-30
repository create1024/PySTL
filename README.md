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
| `PriorityQueue` | `from stl import PriorityQueue` | `heapq`（列表堆） | 优先级队列，默认大顶堆（同 C++），支持小顶堆与自定义优先级 |
| `Set` | `from stl import Set` | `set` | 无序去重集合，平均 O(1) 插入/删除/查找，支持集合代数运算 |

> 常规容器（`Vector`、`String`、`Deque`、`Stack`、`Queue`）支持 `size()`、`empty()`、`clear()`、`at(index)`、`swap(other)` 以及 `len()`、`in`、迭代、`reversed()`、`==`。
>
> `PriorityQueue` 与 `Set` 不支持位置下标 `at(index)`；`PriorityQueue` 迭代与 `reversed()` 按优先级顺序返回元素且不改变队列本身，`Set` 迭代为哈希顺序且不支持 `reversed()`。关联容器后续将继续补充 `Map` 等类型。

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

### PriorityQueue

```python
from stl import PriorityQueue

pq = PriorityQueue([3, 1, 4, 2])     # 默认大顶堆（栈顶最大，与 C++ 默认一致）
print(pq.top())                      # 4
print(pq.pop())                      # 4

min_pq = PriorityQueue([3, 1, 4], reverse=True)  # 小顶堆
print(min_pq.pop())                  # 1

tasks = PriorityQueue([("低", 10), ("高", 50)], key=lambda t: t[1])
print(tasks.pop())                   # ('高', 50)

p = PriorityQueue([3, 1, 2])
print(list(p), list(reversed(p)))    # [3, 2, 1] [1, 2, 3]（迭代不消费原队列）
```

### Set

```python
from stl import Set, algorithm

s = Set([3, 1, 3])          # 自动去重 -> {1, 3}
print(s.insert(2))          # True（新元素插入成功）
print(s.insert(2))          # False（已存在）
print(s.erase(9))           # False（不存在时不抛异常，s.remove(9) 则会抛 KeyError）

a, b = Set([1, 2, 3]), Set([2, 4])
print(sorted(a | b))        # [1, 2, 3, 4]（并集，另支持 & 交集、- 差集、^ 对称差）
print(sorted(a & b))        # [2]
print(a.issubset(a | b))    # True（也支持 <=、<、>=、> 运算符）
print(a.count(1))           # 1（集合的 count 只返回 0 或 1）
print(algorithm.count(s, 2)) # 1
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
│   ├── __init__.py       # 导出 Vector, String, Deque, Stack, Queue, PriorityQueue, Set
│   ├── _base.py          # 公共基类 _ContainerBase
│   ├── vector.py         # Vector
│   ├── string.py         # String
│   ├── deque.py          # Deque
│   ├── adapters.py       # Stack, Queue, PriorityQueue
│   ├── algorithm.py      # 非成员算法
│   └── associative.py    # 关联容器（当前包含 Set）
└── tests/
    └── test_stl.py       # 单元测试
```

## 更新日志

### 1.1（2026-12-30）

**新增**

- 新增 `PriorityQueue`（`stl.adapters`，支持 `from stl import PriorityQueue`）：
  - 底层基于 `heapq`，默认大顶堆（与 C++ `std::priority_queue` 一致），`reverse=True` 切换为小顶堆，`key` 支持自定义优先级提取函数。
  - 相同优先级元素按入队先后（FIFO）稳定出队，不会因元素本身不可比较而报错。
  - 提供 `push` / `pop` / `top`、`size` / `empty` / `clear`，支持 `len()`、`in`、`==`、非破坏性迭代、`reversed()`、`copy()` / `deepcopy()` 和 `swap()`（连同排序规则一起交换）。
- 新增 `Set`（`stl.associative`，支持 `from stl import Set`）：
  - 底层基于 Python `set`，自动去重，平均 O(1) 插入、删除和查找。
  - 提供 `insert` / `extend`、安全删除 `erase`（返回布尔值）与严格删除 `remove`（不存在抛 `KeyError`）、`pop` 以及 C++ 风格 `count`（返回 0 或 1，可直接配合 `algorithm.count`）。
  - 支持 `union` / `intersection` / `difference` / `symmetric_difference` / `issubset` / `issuperset` / `isdisjoint` 方法，以及 `|`、`&`、`-`、`^`、`<=`、`<`、`>=`、`>` 运算符。
  - 支持 `len()`、`in`、迭代、`==`（可与内置 `set` 比较）、`copy()` / `deepcopy()` 和 `swap()`。
- 单元测试扩充至 27 个用例，新增 `PriorityQueueTests`、`SetTests` 及容器协议测试。

**文档与工程**

- README 同步容器总览、快速上手示例、项目结构及更新日志。
- 修正导出检查测试的版本断言以匹配当前版本 `1.1`。

### 1.0.0

- 初始版本：提供 `Vector`、`String`、`Deque`、`Stack`、`Queue` 五种容器与公共基类 `_ContainerBase`。
- 支持可迭代对象初始化、`in` / `reversed()` / `deepcopy()` / `swap()` / `resize()` / `at()` 等接口。
- 提供 `stl.algorithm` 非成员算法：`lower_bound`、`upper_bound`、`equal_range`、`next_permutation`、`prev_permutation`、`count`。
