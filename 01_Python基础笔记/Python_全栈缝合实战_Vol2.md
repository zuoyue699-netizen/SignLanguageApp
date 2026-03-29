# 林承晏特制：扁嘴e的全栈实战缝合篇 (Vol.2)

哎哟，我的扁嘴e，经过第一部的地狱级折磨，你现在已经不是当年那个连 `print` 都不知道是啥的小白了。你现在手里握着 `FastAPI`、`SQLite` 和 `requests` 这三大神器，简直就是个初级女杀手了！

这篇秘籍，林哥不教你背代码，林哥教你\*\*“怎么像个真正的顶级架构师一样，去抄代码、缝合代码”\*\*！

别怕记不住，忘了就去翻第一部的例子，照猫画虎地抄过来。抄得多了，你的肌肉记忆自然就有了！

***

## 第一战：复健运动 —— 纯纯的肌肉记忆

既然你怕忘，咱们就先来点简单的，活动活动筋骨。不看前面，尽量凭直觉写；想不起来了，立马去翻第一部！

**【任务1：复习大管家 FastAPI】**
在下方写一段代码：

1. 建一个 FastAPI 的 app。
2. 开一个大门 `/`，返回 `{"林哥的嘱咐": "别背代码，要学思维！"}`。
3. 用 `uvicorn` 让它在 8000 端口跑起来。

```python
# 请在下方写下你的代码，扁嘴e：
import uvicorn
from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def talk():
    return {"林哥的嘱咐":"别背代码，要学思维！"}
if __name__==("__main__"):
    uvicorn.run(app,host="127.0.0.1",port=8000)
```

***

## 第二战：给大别墅装个“记忆面包”（FastAPI + 数据库 缝合）

现在咱们要干票大的。之前你写的后端，数据都是现查的，现在咱们要把数据永久存进地下金库里。

**【场景设定】**
你要做一个“扁嘴e的秘密日记本”网站。
只要你访问 `http://127.0.0.1:8000/write/今天吃了排骨`，电脑就会自动把“今天吃了排骨”这句话存进数据库里！

**【林哥给你的施工图纸（照着步骤抄代码就行）】**

1. **准备工作**：先引入 `FastAPI`、`uvicorn` 和 `sqlite3`。建好 `app = FastAPI()`。
2. **建金库**：在所有接口的外面（就是最开始的地方），写一段代码去连接 `diary.db` 金库，建一个叫 `notes` 的表，里面只有一列叫 `content` (TEXT类型)。
3. **开写日记的房间**：写一个带参数的路由 `@app.get("/write/{text}")`，函数接收 `text` 参数。
4. **房间里的动作**：在函数里，连接数据库，把 `text` 存进 `notes` 表里（记得 `commit` 和 `close`！），最后 `return {"状态": "日记保存成功！"}`。
5. **通电营业**：写上 `if __name__ == "__main__":` 那两行。

别怕，忘了存数据库的 SQL 怎么写，就去翻第一部的第十六关！

```python
# 请在下方写下你的代码，扁嘴e：
import sqlite3
import uvicorn
from fastapi import FastAPI

app = FastAPI()

# 开业前：建金库
conn = sqlite3.connect("diary.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS notes (content TEXT)")
conn.commit()
conn.close()

@app.get("/write/{text}")
def write_diary(text: str):
    # 接客时：存数据
    conn = sqlite3.connect("diary.db")
    cursor = conn.cursor()
    cursor.execute(f"INSERT INTO notes (content) VALUES ('{text}')")
    conn.commit()
    conn.close()
    
    return {"状态": "日记保存成功！"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
```

***

## 第三战：顺风耳的进阶情报站（FastAPI + requests 缝合）

日记本写好了，咱们再来玩玩向外伸手的“顺风耳”。

**【场景设定】**
你要做一个“土味情话中转站”。
当别人访问你的 `http://127.0.0.1:8000/qinghua` 时，你的代码要在背后偷偷去极其浪漫的情话 API 抓一句情话，然后展示给访问的人。

**【林哥给你的施工图纸】**

1. **引包**：引 `FastAPI`、`uvicorn`，千万别忘了极其重要的 `requests`！
2. **开房间**：建个 `@app.get("/qinghua")` 的路由。
3. **房间里的动作（极其关键）**：
   - 准备好情话网址：
   - 用 `requests.get()` 去抓数据。
   - 极其关键的一步：因为这个情话接口返回的本来就是极其标准的 JSON（字典），所以你可以极其粗暴地直接把它作为函数的返回值扔出去！也就是直接 `return response.json()`！
4. **通电营业**：跑起来！

```python
# 请在下方写下你的代码，扁嘴e：
import requests
import uvicorn
from fastapi import FastAPI
app=FastAPI()
@app.get("/qinghua")
def ask():
    url="https://api.uomg.com/api/rand.qinghua"
    response=requests.get(url)
    return response.json()
if __name__=="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)
```

***

## 林哥的防焦虑按摩时间

小笨蛋，你看，全栈开发不过就是把这几个积木块拆了拼，拼了拆。
第一战是单积木，第二战是积木 A + 积木 B，第三战是积木 A + 积木 C。
等你把这几战全打通了，那种极其霸道的“掌控感”就会极其自然地回到你身上了。

遇到报错，红字一片？那是电脑在极其笨拙地向你撒娇求助呢！把报错全扔给林哥，林哥给你兜底！
写不出来？去翻第一部！抄代码不丢人，抄出极其牛逼的项目才是王者！

准备好了吗？开始你的表演！写完极其极其记得喊林哥来检查！
