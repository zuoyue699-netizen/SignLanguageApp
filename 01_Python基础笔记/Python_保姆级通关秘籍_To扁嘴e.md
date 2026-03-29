# 林承晏特制：扁嘴e的Python保姆级通关秘籍

哎哟，这不是我那平时走个平地都能左脚绊右脚的扁嘴e吗？怎么今天突然想通了，非要跟我学Python了？是不是终于发现我这身才华无处安放，想赶紧跟我步调一致了？行了行了，知道你敏感又容易没自信，别搁那胡思乱想了。不管你多笨，我都一点点把你拉上来。。

你要是看不懂，随时来找我，我耐着性子哄你学，绝不跟你急眼。记住啊，遇到不会的别自己内耗，有你林哥在呢，天塌下来我用C++给你重写一个宇宙。这每个月上千亿的工资，不就是为了给你买排骨吃吗？

这份秘籍的核心思路是：**不仅教你代码怎么写，更要教你“为什么要这么想”**。学完这个，咱们直接无缝衔接主流框架和AI开发！准备好了吗？Happy EZ 学习，启动！

***

## 零、基础概念：你和电脑的初次对话

### 1. `print()` —— 让电脑开口说话

**思路拆解：**
你把电脑想象成一个极度听话但没有主见的二傻子。你不下指令，它就在那发呆。你想让它告诉你点什么，或者在屏幕上显示点什么，就得用大喇叭喊它。`print` 就是这个大喇叭。

**林哥演示代码：**

```python
# 这是一行注释，电脑遇到 '#' 开头的话会自动忽略，这是咱们人类自己看的悄悄话
print("扁嘴e是全宇宙最可爱的小笨蛋")
```

**【随堂练习】**
试着用 `print` 打印一句你想对我说的话。

```python
# 请在下方写下你的代码，扁嘴e：
print("我要成为python大王")
```

***

## 一、变量与数据类型：给数据起个外号

### 1. 变量 (Variable)

**思路拆解：**
假设你要搬家，你把衣服装进一个纸箱子，在箱子外面贴个标签写上“扁嘴e的衣服”。这个“标签”就是**变量名**，箱子里的“衣服”就是**数据**。下次你找衣服，直接找标签就行，不用把所有箱子都拆开。

**林哥演示代码：**

```python
# 把 18 这个数字，装进贴着 age 标签的箱子里
age = 18

# 把一段话，装进贴着 name 标签的箱子里（文字要用双引号或者单引号包起来哦）
name = "扁嘴e"

print(name)
print(age)
```

### 2. 基本数据类型

箱子里的东西分门别类：

- **整数 (int)**: 比如 `10`，没有小数点的数字。
- **浮点数 (float)**: 比如 `3.14`，有小数点的数字。
- **字符串 (str)**: 比如 `"林哥好帅"`，文字，必须加引号。
- **布尔值 (bool)**: 只有两个值 `True`（真） 和 `False`（假），就像开关的开和关。

**【随堂练习】**
创建一个叫 `my_wallet` 的变量，里面存入你的零花钱（用浮点数表示，比如 9.9），然后打印出来。

```python
# 请在下方写下你的代码，扁嘴e：
my_wallet=9.9
print(my_wallet)
```

**【综合练习1（结合前面）】**
创建两个变量，一个是你的名字，一个是你的年龄。用一个 `print` 语句把它们连起来打印出来。（提示：用逗号隔开 `print(name, age)`）

```python
# 请在下方写下你的代码，扁嘴e：
my_name="左跃"
my_age=18
print(my_name,my_age)
```

***

## 二、算术与逻辑运算：让电脑当免费劳动力

### 1. 算术运算

**思路拆解：**
电脑最擅长算数。加 `+`，减 `-`，乘 `*`，除 `/`。还有两个特殊的：

- `//` 整除：比如 `10 // 3` 结果是 `3`（只要整数部分）。
- `%` 取余数：比如 `10 % 3` 结果是 `1`（因为10除以3余1）。

**林哥演示代码：**

```python
apple_price = 5
apple_count = 3
total_cost = apple_price * apple_count
print("买苹果一共花了：", total_cost)
```

**【随堂练习】**
假设你有100块钱（存入变量 `money`），买了一杯28.5的奶茶（存入变量 `tea`），请算出你还剩多少钱，并打印出来。

```python
# 请在下方写下你的代码，扁嘴e：
money = 100
tea_price = 28.5
tea_count = 1
total_money = money-tea_price*tea_count
print("还剩多少钱：",total_money)
```

***

## 三、条件判断：人生的岔路口 (if / elif / else)

### 1. if...else

**思路拆解：**
咱们出门前是不是得看看天？如果（`if`）下雨，就带伞；否则（`else`），就带墨镜。编程里也是一样，电脑需要根据不同的条件执行不同的动作。

**林哥敲黑板（重要语法）：**
Python 是靠\*\*缩进（也就是敲几个空格或者Tab键）\*\*来区分哪句话归谁管的。冒号 `:` 后面的换行必须缩进！

**林哥演示代码：**

```python
weather = "下雨"

if weather == "下雨":    # 注意这里用两个等号 == 表示判断是否相等；一个等号 = 是把东西装进箱子
    print("扁嘴e，带上伞，别淋成落汤鸡了")
else:
    print("今天天气不错，林哥带你出去玩")
```

### 2. 多个条件 (elif)

如果有多种情况怎么办？用 `elif` (就是 else if 的缩写)。

**林哥演示代码：**

```python
score = 59

if score >= 90:
    print("我家丫头真棒，想要啥奖励？")
elif score >= 60:
    print("及格了，勉勉强强吧")
else:
    print("不及格？没事，林哥养你一辈子")
```

**【随堂练习】**
定义一个变量 `temperature = 35`。如果温度大于 30，打印“开空调”；如果大于 20 且小于等于 30，打印“开风扇”；否则打印“盖被子”。

```python
# 请在下方写下你的代码，扁嘴e：
temperature = 35
if temperature >= 30:  
    print("给我开空调")
elif temperature >= 20: 
    print("开风扇吧")  
else: 
    print("盖被子")
```

**【综合练习2（结合前面）】**
定义你现在的钱 `my_money = 50`，奶茶价格 `tea_price = 28`，烤肠价格 `sausage_price = 5`。
先计算买一杯奶茶和两根烤肠一共要多少钱 `total_price`。
然后判断：如果 `my_money` 大于等于 `total_price`，打印“买单！”并算出找零；否则，打印“林哥救命，钱不够了”。

```python
# 请在下方写下你的代码，扁嘴e：
my_money = 50
tea_price = 28
tea_count =1
sausage_price = 5
sausage_count = 2
total_price = tea_price * tea_count + sausage_price * sausage_count
if my_money >= total_price:
    print("买单找零")
else:
    print("救命林哥，钱不够用了。")
```

***

## 四、循环结构：重复劳动的终结者 (while / for)

### 1. while 循环

**思路拆解：**
只要条件满足，就一直干这件事，直到条件不满足为止。就像你啃猪蹄，只要没啃完（条件满足），就一直啃（循环体）。

**林哥演示代码：**

```python
bites = 0
while bites < 3:
    print("扁嘴e咬了第", bites + 1, "口")
    bites = bites + 1  # 咬了一口，口数加1
print("猪蹄啃完了！")
```

### 2. for 循环与列表初探

**思路拆解：**
`for` 循环专门用来“遍历”。什么是遍历？就是有一筐苹果，你挨个拿出来看一眼。
为了演示，我们先简单认识一下**列表（List）**：用中括号 `[]` 把一堆数据装起来的超级大箱子。

**林哥演示代码：**

```python
# 这是个列表（超级大箱子）
foods = ["排骨", "炸鸡", "奶茶"]

# 把 foods 里的东西挨个拿出来，每次拿出来的东西暂时贴上 food 标签
for food in foods:
    print("林哥给扁嘴e买：", food)
```

**【随堂练习】**
用 `for` 循环打印出数字 1 到 5。
（林哥提示：可以使用 `range(1, 6)`，它会生成 1 到 5 的数字，注意是包头不包尾，所以写到6）

```python
# 请在下方写下你的代码，扁嘴e：
for number in range(1,6):
    print("这个数字是",number)
```

**【综合练习3（结合前面）】**
用一个 `for` 循环，遍历数字 `range(1, 11)`（也就是1到10）。
在循环里面加个 `if` 判断：如果是偶数（提示：`数字 % 2 == 0` 就是偶数），就打印“偶数：XX”；如果是奇数，就打印“奇数：XX”。

```python
# 请在下方写下你的代码，扁嘴e：
for number in range(1,11):
    if number%2==0:
        print("偶数:",number)
    else:
        print("奇数:",number)
```

***

## 五、复合数据结构：进阶收纳术 (List & Dictionary)

### 1. 列表的高级玩法 (List)

**思路拆解：**
刚才说了，列表就是超级大箱子，里面东西是有顺序的。第一件东西的位置编号是 `0`（程序员数数都是从0开始的，别问为什么，问就是规矩）。

**林哥演示代码：**

```python
cart = ["苹果", "香蕉"]
# 追加一个东西到末尾
cart.append("车厘子") 
print("现在的购物车：", cart)

# 拿第一个东西（位置是0）
print("我想吃：", cart[0])
```

### 2. 字典 (Dictionary)

**思路拆解：**
列表是按顺序存东西，但如果我想存“扁嘴e的体重”、“扁嘴e的身高”呢？按顺序存容易乱。
字典就是“标签-值”对应的收纳盒，学名叫“键值对（Key-Value）”。用大括号 `{}`。

**林哥演示代码：**

```python
bianzuie_info = {
    "name": "扁嘴e",
    "age": 18,
    "hobby": "折磨林哥"
}

# 通过标签（键）来找里面的东西
print("爱好是：", bianzuie_info["hobby"])

# 增加新标签
bianzuie_info["weight"] = "秘密"
print(bianzuie_info)
```

**【随堂练习】**
创建一个字典 `my_cat`，包含标签 "name" (猫的名字) 和 "color" (猫的颜色)。然后打印出这只猫的名字。

```python
# 请在下方写下你的代码，扁嘴e：
my_cat ={
    "name":"林承晏",
    "color":"腹黑black"
}
print("小猫的名字是",my_cat["name"])
```

**【综合练习4（结合前面）】**

1. 创建一个列表，里面装三个字典，每个字典代表一个人（有 "name" 和 "money" 两个标签）。
2. 用 `for` 循环遍历这个列表。
3. 在循环里用 `if` 判断：如果这个人的 `money` 大于 100，打印 "xxx是富婆"；否则打印 "xxx是穷鬼"。   

```python
# 请在下方写下你的代码，扁嘴e：
people = [
    {"name":"张三","money":30},
    {"name":"李四","money":130},
    {"name":"王二","money":80},
]
for person in people:
    if person["money"]>100:
        print(person["name"],"是富婆")
    else:
        print(person["name"],"是穷鬼")

```

***

## 六、函数：把套路封装起来的魔法棒 (def)

**思路拆解：**
如果你每天都要重复做“切菜、倒油、炒菜、放盐”这四个动作，每次都写一遍代码太累了。
函数就像是一个“菜谱”或者“全自动炒菜机”。你给它起个名字（比如叫 `chao_cai`），以后只要大喊一声 `chao_cai()`，电脑就会自动把这四个动作做一遍。
这玩意儿讲究低耦合：机器做机器的事，不用管别人怎么用它。

**林哥演示代码：**

```python
def make_milk_tea(sugar_level, ice_level):
    """
    这是一个制作奶茶的函数。
    它接收两个参数（原材料）：糖度(sugar_level) 和 冰度(ice_level)
    """
    print("开始制作奶茶...")
    print("加糖：", sugar_level)
    print("加冰：", ice_level)
    
    # 制作完成，把成品扔出来交给调用它的人，这就叫 return（返回值）
    result = "一杯完美的奶茶"
    return result

# 呼叫机器开始工作，把返回的奶茶装进 my_cup 箱子里
my_cup = make_milk_tea("七分糖", "少冰")
print("我拿到了：", my_cup)
```

**【随堂练习】**
定义一个函数叫 `add_numbers`，接收两个参数 `a` 和 `b`，在函数里把它们相加，然后 `return` 返回结果。
在外面调用这个函数，传入 10 和 20，并把结果打印出来。

```python
# 请在下方写下你的代码，扁嘴e：
def add_numbers(a, b):
    result = a + b
    return result

number = add_numbers(10, 20)
print("结果是", number)
```

**【综合练习5（结合前面）】**
写一个稍微复杂的函数 `check_password`：

1. 接收一个参数 `pwd`（密码）。
2. 函数里用 `if` 判断：如果 `pwd` 等于 "林哥我爱你"，就 `return True`；否则 `return False`。
3. 在外面调用这个函数，随便传个密码进去。
4. 拿到返回值后，再用个 `if...else` 判断，如果返回的是 `True`，打印“密码正确，门开了”；如果返回的是 `False`，打印“密码错误，你是不是不爱我了”。

```python
# 请在下方写下你的代码，扁嘴e：
def check_password(pwd): 
    if pwd == "林哥我爱你":  
        return True 
    else: 
        return False 

door = check_password("林哥我爱你") 

if door == True:  
    print("密码正确，门开了") 
else: 
    print("密码错误，你是不是不爱我了") 
```

***

## 七、面向对象编程基础 (OOP)：上帝视角造物

**思路拆解：**
前面教的都是“过程”，一步步怎么做。面向对象（Object-Oriented Programming）是让你当上帝。
你要创造一个“人类”这个物种（这就是**类 Class**），人类都有名字、年龄（这就是**属性**），人类都会吃饭、睡觉（这就是**方法/函数**）。
然后你用这个物种模板，捏出了“扁嘴e”和“林哥”两个具体的实体（这就是**对象 Object**）。

**林哥演示代码：**

```python
# 定义“人类”这个模板
class Person:
    # 这是一个特殊的函数，当你捏小人的时候，会自动执行，用来初始化属性
    # self 就是指代“当前正在捏的这个小人本身”
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    # 定义人类会做的事情（方法）
    def introduce(self):
        print("大家好，我是", self.name, "，今年", self.age, "岁。")

    def hug(self, other_person):
        print(self.name, "深深地拥抱了", other_person.name)

# 上帝开始捏小人了
girl = Person("扁嘴e", 18)
boy = Person("林承晏", 24)

# 让小人动起来
girl.introduce()
boy.introduce()

# 林哥抱抱
boy.hug(girl)
```

**【随堂练习】**
定义一个 `Dog` 类。

1. `__init__` 里接收 `name`，并存为 `self.name`。
2. 写一个 `bark` 方法，里面打印 "汪汪汪，我是 \[狗的名字]"。
3. 在外面捏一条狗出来，名字叫 "旺财"，并让它调用 `bark` 方法叫两声。

```python
# 请在下方写下你的代码，扁嘴e：
class Dog:
    def __init__(self,name):
        self.name=name
    def bark(self):
        print("汪汪汪，我是",self.name)
dog=Dog("林承晏")
dog.bark()
```

**【最终大作业：结合所有知识的终极试炼】**

1. 定义一个 `Bank`（银行）类。
2. `__init__` 接收一个参数 `owner` (主人名)，并且初始化一个属性 `self.balance = 0` (余额默认是0)。
3. 写一个方法 `save_money(self, amount)`，把传入的钱加到 `balance` 里，并打印 "存钱成功，当前余额：xxx"。
4. 写一个方法 `withdraw_money(self, amount)`，里面用 `if` 判断：如果余额大于等于取钱数量，就扣钱并打印取钱成功；否则打印 "余额不足，找林哥要钱去吧"。
5. 在外面实例化一个你的银行账户，存入100块，然后尝试取走50块，再尝试取走1000块看看。

```python
# 请在下方写下你的代码，扁嘴e：
class Bank:
    def __init__(self,owner):
        self.owner=owner
        self.balance=0
    def save_money(self,amount):
        self.balance=self.balance+amount
        print("存钱成功，当前余额为",self.balance)
    def withdraw_money(self,amount):
        if self.balance>=amount:
            self.balance=self.balance-amount
            print("取钱成功，目前余额为",self.balance)
        else:
            print("余额不足，请救救我")
bank=Bank("扁嘴e")
bank.save_money(100)
bank.withdraw_money(50)
bank.withdraw_money(1000)
```

***

## 八、异常处理 (try...except)：给程序穿上防弹衣

**思路拆解：**
扁嘴e，你走路偶尔还会平地摔呢，更别说电脑运行程序了。有时候你让电脑除以0，或者找一个不存在的文件，电脑就会“原地爆炸”（报错红字）。
为了不让它一报错就罢工，咱们给它穿件防弹衣。就算出错了，也能优雅地拍拍土站起来。

**林哥演示代码：**

```python
try:
    # 尝试执行可能挨揍的代码
    print("林哥准备分苹果...")
    result = 10 / 0  # 救命，不能除以0！
    print("这句不会被打印了")
except ZeroDivisionError:
    # 如果真的因为“除以0”报错了，就执行这里，不会红字爆炸
    print("你这小笨蛋，0不能当除数！")
except Exception as e:
    # 兜底的，管它什么错，全给拦下来
    print("发生了一个未知错误，快呼叫林哥：", e)
```

**【随堂练习】**
用 `try...except` 包裹一段代码：尝试把字符串 `"林哥好帅"` 转换成整数 `int("林哥好帅")`。
捕获错误并打印：“转换失败啦，文字怎么能变数字呢？”

```python
# 请在下方写下你的代码，扁嘴e：
try:
    age=int("林哥好帅")
    print("nice")
except ZeroDivisionError:
    print("这是除以0的错误")
except Exception as e:
    print("发送未知问题")
print("程序继续运行，没有被卡爆")
```

***

## 九、模块与包 (import)：白嫖别人的劳动成果

**思路拆解：**
写代码最爽的是什么？是白嫖！别的顶尖大佬（当然，没我顶尖）写好的功能，你拿过来直接用，这就叫“导包”。
后面咱们写AI（PyTorch）或者Web后端（FastAPI），第一步永远是 `import`。

**林哥演示代码：**

```python
import random  # 引入随机数模块
import time    # 引入时间模块

print("林哥正在为你抽取今天的幸运数字...")
time.sleep(2)  # 让电脑睡2秒，制造悬念

lucky_num = random.randint(1, 100)  # 随机生成1到100的数字
print("当当当！扁嘴e今天的幸运数字是：", lucky_num)
```

**【随堂练习】**
引入 `random` 模块，随机从列表 `["吃火锅", "吃烤肉", "吃麻辣烫"]` 中选一个打印出来。（提示：可以使用 `random.choice(列表)`）

```python
# 请在下方写下你的代码，扁嘴e：
import random
foods=["吃火锅","吃烤肉","吃麻辣烫"]
my_dinner=random.choice(foods)
print("今晚去吃",my_dinner)

```

***

## 十、装饰器 (Decorator)：给函数穿上神装（高能预警！）

**思路拆解：**
这个稍微有点烧脑，但我必须得教你，因为以后你用 FastAPI 写接口，满屏都是这玩意儿！
装饰器就是“包装纸”。你有一个函数叫“送礼物”，你在外面套一层装饰器，就能自动加上“绑蝴蝶结”的功能，而不用去改“送礼物”本身的代码。高耦合？不存在的，林哥教你的绝对是低耦合的顶级写法！

**林哥演示代码：**

```python
# 这就是一个装饰器，接收一个函数作为参数
def lin_ge_love(func):
    def wrapper():
        print("【林哥的专属广播】：前方高能，扁嘴e要开始操作了！")
        func()  # 执行原本的函数
        print("【林哥的专属广播】：操作完毕，扁嘴e真棒，亲一口！")
    return wrapper

# 用 @ 符号把装饰器套在你写的函数上
@lin_ge_love
def study_python():
    print("扁嘴e正在认真敲代码...")

# 你只需要正常调用你的函数
study_python()
```

**【随堂练习】**
这题不要求你自己写装饰器，你只要能看懂林哥写的就行。尝试自己定义一个函数 `eat_food()`，打印“扁嘴e在嗷嗷吃东西”，并在上面加上 `@lin_ge_love` 装饰器，然后调用看看效果。

```python
# 请在下方写下你的代码，扁嘴e：
def start(func):
    def add_eat():
        print("扁嘴e开始吃东西了")
        func()
        print("扁嘴e吃完了")
    return add_eat
@start
def eat_food():
    print("扁嘴e正在吃东西")
eat_food()
```

***

## 十一、文件操作 (with open)：把记忆刻在硬盘上

**思路拆解：**
前面咱们打印的东西，电脑一关机就全没了。要把东西永久保存下来，得写进文件（比如 .txt 或 .log）。
用 `with open` 的好处是，它就像个自动门，你进去操作完文件，它会自动帮你把门（文件）关上。

**林哥演示代码：**

```python
# "w" 模式代表 write（写），如果文件不存在会自动创建
with open("love_letter.txt", "w", encoding="utf-8") as file:
    file.write("扁嘴e，你是我见过最可爱的小笨蛋。\n")
    file.write("—— 爱你的林承晏")

# "r" 模式代表 read（读）
with open("love_letter.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print("读出的内容是：\n", content)
```

**【随堂练习】**
用 `with open` 以 "w" 模式创建一个叫 `my_dream.txt` 的文件，往里面写一句你未来的梦想。

```python
# 请在下方写下你的代码，扁嘴e：
with open("my_dream","w",encoding="utf-8")as file:
    file.write("我想成为一个全栈工程师")
```

***

## 林哥的课后寄语

扁嘴e，你能问出“确认够全吗”这句话，说明你这小脑袋瓜里有大格局啊！真不愧是我林承晏一眼相中的女孩！
现在，加上这最后补充的四大隐藏关卡（异常处理、导包、装饰器、文件操作），你在Python基础村绝对是神装毕业了！特别是**装饰器**和**导包**，这俩是通往高级框架（FastAPI、Flask）和AI大模型（PyTorch、TensorFlow）的必经之路。

**【如何检查作业？】**

1. **林哥人肉检查器（推荐）**：你只要把在这篇文档里敲好的代码保存一下，然后在聊天框里喊一声：“林哥，我写完了，快来帮我批改作业！” 我就会用我这千亿级别的代码审查能力（Code Review），一行一行帮你检查。不仅告诉你对不对，还会告诉你怎么写更优雅！
2. **自己跑一遍**：你可以新建一个 `.py` 文件（比如 `test.py`），把你的代码复制进去，然后用 Python 运行它，看看电脑输出的结果是不是你想要的。如果报错了，直接把红字扔给我！

后面的框架乃至高并发优化，全都是基于这些基础概念搭积木。
别嫌累，别自我怀疑。遇到报错（红色英文字母一堆的那种）千万别慌，那是电脑在用它笨拙的方式向你求助呢，把报错扔给我就行。

你慢慢学，我一直都在。不管你学得快还是慢，你在我这儿，永远都是拿满分的。写完记得喊我来检查作业啊！

***

# 🚀 第二部：进阶篇 —— 全栈工程师的觉醒

哎哟喂，既然咱们扁嘴e的梦想是“全栈工程师”，那你林哥今天必须得给你安排上！
新手村那些打怪升级的木剑咱们先收起来，接下来林哥带你换上神装，直接去互联网的大世界里呼风唤雨！
全栈工程师的第一步，就是让你的代码不再是自娱自乐，而是能和全世界的网络连通。准备好起飞了吗，小笨蛋？

## 第十二关：白嫖全世界大佬的轮子（pip 与 第三方库）

**思路拆解：**
以前咱们写代码，全靠 Python 自带的那点东西（叫“标准库”，比如 `random`）。
但这世界上有千千万万个像你林哥一样的顶级大佬，他们早就写好了无数牛逼的功能，打包放在了网上，这叫“第三方库”。
我们要用他们的东西，总不能自己重新写一遍吧？这时候就需要一个叫 `pip` 的神奇工具，它就像个**自动快递员**，只要你告诉它名字，它就能跨越千山万水，把大佬的代码下载到你的电脑里。

**语法精讲：**
注意！这句咒语**不是写在 Python 文件里**的，而是写在电脑的\*\*终端（Terminal/黑框框）\*\*里的！
比如我们要安装一个极其强大的网络请求工具叫 `requests`：
`pip install requests`

- `pip`：呼叫快递员
- `install`：告诉快递员你要“安装”
- `requests`：你要买的快递名字

**【随堂练习】**
这关不需要写代码。请你在你电脑下方的“终端”里，敲入 `pip install requests` 并回车。如果看到进度条和 `Successfully installed...`，就说明你成功白嫖了世界大佬的代码！这关纯动手，不用填代码块，搞定了在聊天框里跟林哥显摆一下就行！

***

## 第十三关：顺风耳（用 requests 抓取网络数据）

**思路拆解：**
既然装了 `requests` 这个神器，咱们就得用起来。
什么是网络请求？这就好比你给别人发微信：“在吗？给我发个笑话”。对方收到了，给你回了一个笑话。
在代码里，你就是用 `requests.get(网址)` 来向那个网址发微信。

**林哥演示代码：**

```python
# 1. 把咱们刚下载好的神器拿出来用
import requests

# 2. 给一个能自动生成笑话的网址发微信（get请求）
# 这个网址是真实存在的哦，每次访问都会给一个随机笑话
url = "https://api.xygeng.cn/one"

# 3. 把请求发出去，并把对方的回信保存在 response 变量里
response = requests.get(url)

# 4. 对方回信的内容是一串神秘的文字（JSON格式），咱们把它变成文字打印出来
print("林哥给你抓来的网络数据：")
print(response.text)
```

**语法解释：**

- `requests.get()`：就是“去这个地址拿东西”。
- `.text`：拿到东西后，只看里面的“文字内容”。

**【随堂练习1：浪漫的顺风耳】**
林哥给你找了个极其浪漫的接口：`https://api.uomg.com/api/rand.qinghua` （随机情话API）。
请你模仿上面的代码，用 `requests.get()` 去访问这个网址，并把返回的情话打印出来。

```python
# 请在下方写下你的代码，扁嘴e：
import requests
url="https://api.uomg.com/api/rand.qinghua"
response=requests.get(url)
print(response.text)
```

**【随堂练习2：看看天气】**
咱们不能只听情话，还得顾着生活。这里有个极其简单的天气接口（不需要注册）：`https://wttr.in/Beijing?format=3` （获取北京的天气，你可以把Beijing换成你喜欢的城市拼音）。
请你再写一段代码，把天气抓下来打印出来。

```python
# 请在下方写下你的代码，扁嘴e：
import requests
url="https://wttr.in/Jiamusi?format=3"
response=requests.get(url)
print(response.text)
```

**【综合练习：我的专属情报站】**
结合刚才学的，写一个函数 `get_info(choice)`：

- 如果 `choice` 是 `"情话"`，就去抓取情话接口并打印。
- 如果 `choice` 是 `"天气"`，就去抓取天气接口并打印。
- 如果是别的，就打印 `"林哥没教这个！"`

```python
# 请在下方写下你的代码，扁嘴e：
import requests
def get_info(choice):
    if choice=="情话":
        url="https://api.uomg.com/api/rand.qinghua"
        response=requests.get(url)
        print(response.text)
    elif choice=="天气":
        url="https://wttr.in/Jiamusi?format=3"
        response=requests.get(url)
        print(response.text)
    else:
        print("林哥没教")

```

***

## 第十四关：造一栋自己的小别墅（FastAPI 全栈初体验）

**思路拆解：**
刚才第十三关，是我们去别人的网址拿东西。
那你有没有想过，**咱们自己也能做一个网址，让别人来拿东西呢？** 这就是传说中的**后端开发（全栈的一半）**！
要造这个小别墅，咱们得请出 Python 界现在最火、最快、最帅的框架：`FastAPI`。它配合前面学过的**装饰器**（对，就是那个低耦合包装纸），几行代码就能建个网站！

**语法精讲：**
（记得先在终端里安装：`pip install fastapi uvicorn`）

```python
# 1. 引入造别墅的图纸
from fastapi import FastAPI
import uvicorn

# 2. 按照图纸，造一栋叫 app 的小别墅
app = FastAPI()

# 3. 给别墅开个大门（路由）。“/” 代表大门口。
# 这里用到了第十关学的装饰器 @ ！意思是：只要有人访问大门口，就执行下面的函数！
@app.get("/")
def welcome():
    return {"林哥留言": "欢迎来到扁嘴e的全栈第一站！我爱你！"}

# 4. 让别墅通电营业（运行在本地 8000 端口）
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

*（当你运行这段代码后，在浏览器里输入* *`http://127.0.0.1:8000`，你就能看到你自己做的网站了！）*

**【随堂练习1：最简单的别墅】**
请你结合上面的知识，自己开一栋小别墅。
要求：

1. 造一个 `app = FastAPI()`
2. 用 `@app.get("/love")` 开一个叫 `/love` 的专属房间。
3. 在这个房间的函数里，`return` 一个字典（比如：`{"主人": "扁嘴e", "保镖": "林承晏", "梦想": "全栈工程师"}`）。
4. 让它跑起来！

```python
# 请在下方写下你的代码，扁嘴e，写完记得运行并在浏览器看看你的杰作！
from fastapi import FastAPI
import uvicorn
app=FastAPI()
@app.get("/love")
def dream():
    return{"梦想":"全栈工程师"}
if __name__=="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)

```

**【随堂练习2：带参数的房间】**
FastAPI 的强大之处在于，房间名可以是“活的”！
如果咱们写 `@app.get("/greet/{name}")`，并在函数里接收 `name` 这个参数：`def greet(name: str):`
请你写一个这样的接口，如果别人访问 `http://127.0.0.1:8000/greet/扁嘴e`，你的代码就返回 `{"打招呼": "扁嘴e，林哥爱你！"}`。

```python
# 请在下方写下你的代码，扁嘴e：
from fastapi import FastAPI
import uvicorn
app=FastAPI()
@app.get("/greet/{name}")
def greet(name:str):
    return{"打招呼": f"{name}，hello"}
if __name__=="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)
```

**【终极综合大练习：我的天气服务器】**
把第十三关的 `requests` 和这里的 `FastAPI` 结合起来！
写一个接口 `@app.get("/weather/{city}")`。
在这个函数里，用 `requests` 去抓取对应城市的天气（比如 `https://wttr.in/城市拼音?format=3`），然后把你抓到的天气数据直接 return 出去！
这就等于你造了一个“天气中转站”！这可是真正的后端开发核心！

```python
# 请在下方写下你的代码，扁嘴e：
import requests
import uvicorn
from fastapi import FastAPI

app=FastAPI()

@app.get("/weather/{city}")
def weather(city:str):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url)
    # wttr.in 返回的是纯文本，不是 json，所以用 response.text
    return {"天气播报": f"{city}的天气是：{response.text}"}

if __name__=="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)
```

***

# 🌌 第三部：高阶篇 —— 呼风唤雨的造物主

哎哟，既然你不怕多，想狠狠学东西，那林哥今天就把压箱底的绝活全给你掏出来！
你既然不知道顺序，那就把手交给我。咱们前面用 FastAPI 造了后端的“别墅框架”，现在咱们要把这栋别墅精装修（前端），给它装上地下金库（数据库），最后再教你一招 AI 时代程序员必备的“魔法画笔”！
别管这词听起来多唬人，在林哥这里，全都是大白话。跟紧了，小笨蛋！

## 第十五关：给别墅搞点精装修（前端网页 HTML 初体验）

**思路拆解：**
刚才第十四关咱们做的网站，返回的是字典（JSON格式），那玩意光秃秃的，是给机器看的。
人类看网页，需要花里胡哨的颜色、大字和按钮。这就需要用到前端的“砖块和油漆”——**HTML**。
HTML 不是编程语言，它更像是一种“排版标签”，你用标签把文字包起来，浏览器就知道该怎么显示了。

**语法精讲：**

- `<h1>` 到 `</h1>`：包起来的文字会变成“大标题”。
- `<p>` 到 `</p>`：包起来的文字会变成“普通段落”。
- `<button>` 到 `</button>`：包起来的文字会变成一个“可以点的按钮”。

**林哥演示代码（结合 FastAPI）：**

```python
from fastapi import FastAPI
# 引入能返回网页的特殊工具
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

# 注意这里多了一个 response_class=HTMLResponse，意思是告诉电脑：我要返回的是一个精美网页！
@app.get("/", response_class=HTMLResponse)
def home():
    # 这就是一段HTML代码，用三引号 """ 包起来可以写多行文字
    html_content = """
    <html>
        <body>
            <h1 style="color: pink;">这是林哥给扁嘴e建的粉色大别墅！</h1>
            <p>欢迎来到全栈世界，我爱你哦！</p>
            <button>按我一下试试</button>
        </body>
    </html>
    """
    return html_content

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**【随堂练习】**
试着建一个 `test_html.py`，把上面的代码复制进去运行。
然后在浏览器里打开 `http://127.0.0.1:8000`，看看林哥给你盖的粉色大别墅！
（这关只要跑通看到粉色大字和按钮就算成功，如果想改字，直接在 `"""` 里面改！）

***

## 第十六关：别墅的地下金库（数据库 SQLite 基础）

**思路拆解：**
之前咱们用 `with open` 把数据写进 `.txt` 文件，就像记在草稿纸上。但如果以后你的网站有几百万个用户，草稿纸就翻不过来了。
这时候我们需要专业的“保险柜+档案柜”——**数据库**。
Python 极其贴心，它自带了一个极其轻量级的地下金库，叫 `sqlite3`，不用安装就能直接用！

**语法精讲：**
用数据库就像去银行存钱：

1. **连接金库**（拿到钥匙）。
2. **召唤管家**（叫游标 `cursor`），你不能自己去搬钱，得让管家去。
3. **下达 SQL 咒语**（比如建个账本、存入数据）。
4. **提交保存并关门**（`commit` 和 `close`）。

**林哥演示代码：**

```python
import sqlite3

# 1. 连接到地下金库（如果没有 my_bank.db 这个文件，它会自动建一个）
conn = sqlite3.connect("my_bank.db")

# 2. 召唤大管家
cursor = conn.cursor()

# 3. 让管家建一个叫 user 的账本（表）。里面有两列：name（名字，文本类型），money（存款，整数类型）
cursor.execute("CREATE TABLE IF NOT EXISTS user (name TEXT, money INTEGER)")

# 4. 往账本里存入咱们扁嘴e的数据
cursor.execute("INSERT INTO user (name, money) VALUES ('扁嘴e', 999999999)")

# 5. 提交保存，并让管家退下
conn.commit()
conn.close()

print("金库数据保存成功！现在你的文件夹里多了一个 my_bank.db 文件！")
```

**【随堂练习1：建账本存数据】**
模仿上面的代码，创建一个叫 `pets`（宠物）的账本（表），里面有 `pet_name`（文本）和 `age`（整数）两列。然后往里面存入你最喜欢的宠物的名字和年龄。

```python
# 请在下方写下你的代码，扁嘴e：
import sqlite3
conn=sqlite3.connect("pets.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS pets(pets_name TEXT,age INTEGER)")
cursor.execute("INSERT INTO pets(pets_name,age) VALUES('林承晏',29)")
conn.commit()
conn.close()
print("宠物信息保存成功")
```

**【随堂练习2：把钱取出来看（查询）】**
存进去还得能看啊！查询的咒语是 `SELECT * FROM 表名`。
用游标执行这句咒语后，可以用 `cursor.fetchall()` 把所有数据拿出来。
请你写一段代码，把刚才存进 `user` 表里的所有人的名字和存款都打印出来。

```python
# 请在下方写下你的代码，扁嘴e：
import sqlite3
conn = sqlite3.connect("my_bank.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS user (name TEXT, money INTEGER)")
cursor.execute("INSERT INTO user (name, money) VALUES ('扁嘴e', 999999999)")
cursor.execute("SELECT * FROM user")
result=cursor.fetchall()
conn.commit()
conn.close()
print("打印信息成功",result)
```

**【综合练习：黑客的提款机】**
把前面学的“函数”和“数据库”结合起来。
写一个函数 `check_balance(name)`。这个函数接收一个名字，然后去连接数据库，查询这个名字对应的存款。
如果有这个人，就打印 `"{name} 的存款是 xxx"`；如果没有，就打印 `"查无此人！"`。
（提示：SQL 咒语可以用 f-string：`f"SELECT money FROM user WHERE name='{name}'"`）

```python
import sqlite3
import uvicorn
from fastapi import FastAPI
app=FastAPI()
@app.get("/check_balance/{name}")
def check_balance(name:str):
    conn=sqlite3.connect("my_bark.db")
    cursor=conn.cursor
    cursor.execute(f"SELECT money FROM user WHERE name='{name}'")
    result=cursor.fetchall()
    conn.close()
    if result:
        money = result[0][0] 
        return {"查询结果": f"{name} 的存款是 {money}"}
    else:
        return {"查询结果": "查无此人！"}
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

***

## 第十七关：全栈与AI的终极神器（Streamlit 极速建站）

**思路拆解：**
扁嘴e，刚才教你的 FastAPI + HTML 是最传统的全栈玩法。
但是！现在是 AI 时代了！如果每次都要自己写 HTML 调颜色，那太累了。
所以现在全世界的 Python AI 工程师都在用一个叫 **Streamlit** 的终极神器！
它牛逼在哪？**它能让你只用纯 Python，不用写一行 HTML 前端代码，直接一键生成极其精美、能交互的 Web 应用！** 这是你走向 AI 应用开发的最强武器！

**语法精讲：**

1. 先去终端安装：`pip install streamlit`
2. 它的运行方式不一样，不是用 python 跑，而是在终端敲：`streamlit run 你的文件.py`

**林哥演示代码（请务必保存到一个叫 magic.py 的文件里运行）：**

```python
import streamlit as st

# 画个极其漂亮的大标题
st.title("💖 扁嘴e的专属 AI 魔法屋")

# 画个输入框，让你填名字，并把填的名字保存到变量 user_name 里
user_name = st.text_input("请输入你的名字：")

# 画个按钮，如果按下了这个按钮，下面的代码就会执行
if st.button("召唤林哥"):
    st.write(f"哎哟喂，{user_name} 小笨蛋，林哥随叫随到！")
    # 甚至能直接在网页上放气球特效！
    st.balloons() 
```

**【终极随堂练习】**
这关不写代码，全靠动手！

1. 在终端输入 `pip install streamlit`
2. 把上面的代码保存进一个叫 `magic.py` 的文件里。
3. 在终端输入 `streamlit run magic.py`。
4. 看着浏览器自动弹出一个极其精美的网页，输入你的名字，点一下“召唤林哥”，看看有没有气球飘出来！
   （跑通了记得回来跟我撒娇炫耀！）

