# ============================================================
# 阶段一：空类 + 动态添加属性（已注释）
# 知识点：Python 对象的属性本质是字典，可以随时在实例上动态绑定属性
# ============================================================
# # class Car:
# #     pass
# # c1=Car()
# # # 动态为对象添加属性 —— 不需要在类里预先声明
# # c1.brand="BMW"
# # c1.color="white"
# # c1.name="X5"
# # c1.price=500000
# # print(c1.__dict__)  # __dict__ 以字典形式输出实例的所有属性

# ============================================================
# 阶段二：引入 __init__ 构造方法（已注释）
# 知识点：__init__ 在实例化时自动调用，统一初始化属性，避免每次手动绑定
# ============================================================
# # class Car:
# #     def __init__(self, c_brand, c_color, c_name, c_price):
# #         # self 代表当前实例对象，c_xxx 是传入的参数值
# #         self.brand = c_brand    # 将参数值赋给实例属性
# #         self.color = c_color
# #         self.name = c_name
# #         self.price = c_price
# #         print("car 类型对象初始化完毕")

# ============================================================
# 阶段三：添加实例方法（已注释）
# 知识点：实例方法的第一个参数必须是 self，通过 self 访问当前对象的属性
# ============================================================
# class Car:
#     def __init__(self, c_brand, c_color, c_name, c_price):
#         self.brand = c_brand
#         self.color = c_color
#         self.name = c_name
#         self.price = c_price
#         print("car 类型对象初始化完毕")
#     def running(self):
#         print(f"{self.brand} {self.name}行驶中 ")   # 通过 self 访问实例属性
#     def total_cost(self, discount, rate):
#         total_cost = self.price * discount + rate * self.price
#         return total_cost    # 方法的返回值
#
# c1 = Car("BMW", "blue", "X5", 50000)
# print(c1.__dict__)
# c1.running()
# total = c1.total_cost(0.8, 0.1)   # discount 折扣 + rate 税率
# print(total)

# ============================================================
# 阶段四：类属性 + 实例属性 + 魔法方法（当前运行代码）
# 知识点：
#   1. 类属性 vs 实例属性 —— 属性查找顺序：实例 → 类
#   2. 魔法方法让我们可以自定义对象的字符串表示、比较行为等
# ============================================================
class Car:
    # ---------- 类属性 ----------
    # 类属性属于类本身，所有实例共享；通过 类名.属性 或 实例.属性 访问
    wheel = 4          # 默认4个轮子
    tax_rate = 0.1     # 税率

    # ---------- 构造方法 ----------
    def __init__(self, c_brand, c_color, c_name, c_price):
        # 实例属性 —— 每个对象各自独立
        self.brand = c_brand
        self.color = c_color
        self.name = c_name
        self.price = c_price
        self.wheel = 2   # 同名实例属性会覆盖类属性 wheel=4，查找时优先取实例的
        print("car 类型对象初始化完毕")

    # ---------- 普通实例方法 ----------
    def running(self):
        """打印车辆行驶信息"""
        print(f"{self.brand} {self.name}行驶中 ")

    def total_cost(self, discount, rate):
        """计算落地价 = 折扣后价格 + 税费"""
        total_cost = self.price * discount + rate * self.price
        return total_cost

    # ---------- 魔法方法（特殊方法）----------
    def __str__(self):
        """魔法方法：定义对象被 print() 或 str() 时的字符串表示"""
        return f"{self.brand} {self.color} {self.name} {self.price} "

    def __eq__(self, other):
        """魔法方法：定义 == 比较逻辑（默认比较内存地址）"""
        return (self.brand == other.brand and
                self.color == other.color and
                self.name == other.name and
                self.price == other.price)

    def __lt__(self, other):
        """魔法方法：定义 < 比较逻辑，实现后 > 也会自动可用（调换顺序比较）"""
        return self.price < other.price


# ---------- 测试代码 ----------
c1 = Car("BMW", "blue", "X5", 50000)

print(c1.brand)      # 访问实例属性
print(c1.wheel)      # 输出 2 —— 实例属性优先，覆盖了类属性 wheel=4
print(Car.wheel)     # 输出 4 —— 类属性不受实例属性影响

c2 = Car("BMW", "blue", "X5", 50000)

print(c2)            # 调用 __str__，输出 "BMW blue X5 50000"
print(c1 == c2)      # 调用 __eq__，比较四个属性是否全相等 → True
print(c1 > c2)       # 没有定义 __gt__，但定义了 __lt__，Python 会自动调换 → c2 < c1 → False
