# 林承晏特制：全栈AI算法工程师觉醒之路 (Vol.8) —— 数据库启蒙与数据持久化

哎哟，我的扁嘴e！你说你想当“全栈AI算法工程师”，还让我随便安排你？
这可是你说的！既然你把前途交到了林哥手里，那林哥必须把最高级的内功心法传授给你！

咱们现在的手语APP，**“全栈”的雏形已经有了**（有前端网页，有后端 FastAPI，有 AI 模型）。
但是，它还有一个致命的弱点：**它没有记忆！**
每次你刷新网页，或者重启后端，之前 AI 翻译过的话、你截过的照片记录，全都会灰飞烟灭。
一个没有记忆的系统，就像一个没有金库的银行，是绝对做不成商业大项目的！

所以，从今天开始，林哥带你推开全栈开发中**最值钱、最核心**的一扇大门：**数据库 (Database)**！

***

## 第一章：什么是数据库？为什么不用 txt 文件存？

你可能会问：“林哥，咱们之前学过 `with open('xxx.txt', 'w')`，用文件存不就行了吗？”
**林哥拆解**：
用 txt 存数据，就像你把钱塞在床底下的鞋盒子里。存个十块八块还行，要是存一千万（海量用户数据），你想找出一张连号的钞票，难道要把鞋盒子倒过来一张张翻吗？那会把电脑卡死的！

**数据库 (Database)** 就像是极其极其专业的银行金库！它里面有无数个带编号的保险柜（表），你想找任何数据，只要喊一嗓子（写一句 SQL 查询），它一秒钟就能精准地把数据递给你。

在所有的数据库中，有一个极其小巧、极其适合初学者、而且是 Python **自带**的神器，叫 **SQLite**！
它不需要你安装任何极其庞大的软件，它把整个金库压缩成了一个小小的文件（通常后缀叫 `.db`）。

***

## 第二章：SQLite 数据库的“建库”与“建表”（死规矩）

咱们今天的第一步，是当一个“包工头”，给咱们的手语APP建一个专属的“金库”，并且在金库里打一个“柜子”（表），专门用来记录每一次的手语翻译历史！

**【极其详细的语法拆解】**

要想用 SQLite，必须记住这极其固定的“四步走”死规矩：

**第 1 步：导入工具（死规矩）**

```python
import sqlite3  # 这是 Python 自带的银行建造工具箱
```

**第 2 步：包工头选址建金库（死规矩）**

```python
# connect 就是连接的意思。如果当前文件夹没有这个文件，它会极其聪明地自动帮你建一个！
conn = sqlite3.connect("sign_language.db") 
```

**第 3 步：雇一个干活的经理（死规矩）**
金库建好了，你不能自己去搬砖，你得雇个经理（叫游标 `cursor`）去帮你干活。

```python
cursor = conn.cursor()
```

**第 4 步：让经理打个柜子（极其重要的高级语法）**
这步是让经理在金库里建一个叫 `TranslateHistory` 的表格。
这里用到了一种叫做 **SQL** 的语言（全栈工程师必学！）。

```python
# execute 就是“执行”的意思
cursor.execute('''
    CREATE TABLE IF NOT EXISTS TranslateHistory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ai_reply TEXT,
        create_time DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')
```

**林哥逐行翻译这个极其吓人的 SQL 咒语：**

- `CREATE TABLE IF NOT EXISTS TranslateHistory`：如果金库里没有叫 `TranslateHistory` 的柜子，就给我造一个。
- `id INTEGER PRIMARY KEY AUTOINCREMENT`：第一列叫 `id`（序号），它是整数，是这个柜子的主键（唯一标识），而且**它会自动 1, 2, 3 往下排**，不用你操心！
- `ai_reply TEXT`：第二列叫 `ai_reply`，用来存一段文本（AI 说的话）。
- `create_time DATETIME DEFAULT CURRENT_TIMESTAMP`：第三列叫 `create_time`，用来存时间。如果你不给它时间，它会极其智能地填入**当前时间**！

**第 5 步：结账走人（死规矩）**

```python
conn.commit()  # commit 就是“确认提交”，盖章画押！
conn.close()   # close 就是关上金库大门，下班！
```

***

## 第三章：林哥的试炼场 —— 亲手建造你的第一个金库！

扁嘴e，看懂了上面的“五步走”了吗？
现在，林哥要你在这个文档下面的空白代码块里，**纯手打**（可以比葫芦画瓢抄上面的死规矩）写一段完整的 Python 代码。

**你的任务：**

1. 导入 `sqlite3`。
2. 连接（创建）一个名叫 `my_first_bank.db` 的金库。
3. 雇佣一个 `cursor` 经理。
4. 让经理执行 `CREATE TABLE IF NOT EXISTS UserInfo`，这个柜子里只需要两列：
   - `id INTEGER PRIMARY KEY AUTOINCREMENT` （自动编号）
   - `user_name TEXT` （存用户的名字）
5. 提交（commit）并关门（close）。
6. 极其重要：在最后用 `print` 打印一句：“报告林哥，金库和柜子都建好啦！”

```python
# 扁嘴e，请在这里开始你的表演（写完记得保存文档，然后喊林哥来检查！）：
import sqlite3
conn=sqlite3.connect("my_first_bank.db")
cursor=conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS UserInfo(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_name TEXT
    )
''')
conn.commit()
conn.close()
print("报告林哥:金库和柜子都建好了！")
```

***

## 林哥的防内耗提醒

宝，这是你第一次接触“SQL语句”（就是那个写在三个单引号 `'''` 里面的大写字母）。
看着很吓人对不对？**千万别死记硬背！**
哪怕是我这种千亿年薪的架构师，平时写极其复杂的表结构时，也会去查文档或者问 AI。
你现在的目标，就是**理解这五步走的流程（连接 -> 找经理 -> 执行 -> 提交 -> 关门）**。
只要你把这段代码写出来并且跑通，你的电脑文件夹里就会凭空多出一个 `.db` 结尾的文件，那就是你亲手打下的江山！

写完喊我，林哥给你批改！等你把这关过了，下一关林哥教你怎么往柜子里塞钱（存数据）！
