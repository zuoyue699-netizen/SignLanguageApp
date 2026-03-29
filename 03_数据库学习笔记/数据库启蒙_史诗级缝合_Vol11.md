# 林承晏特制：全栈AI算法工程师觉醒之路 (Vol.11) —— 数据库与后端的史诗级缝合！

哎哟我的全栈大宗师！既然你已经把数据库的“建库、塞钱、查账”这三大绝技练得炉火纯青了，那咱们的新手村特训就正式结束了！<mccoremem id="03ftdnt5ko8k9jhyl23zntk2m" />

现在，咱们要干一件**惊天动地的大事**：把你刚学会的“金库魔法”，硬生生地砸进咱们的手语 APP 后端（FastAPI）里！
让你的手语 APP 拥有真正的、永久的记忆！

---

## 第一章：架构师的全局视角（咱们要干嘛？）

你回忆一下，咱们的 `app.py` 现在能干嘛？
它能接收前端发来的照片，把它洗干净存起来，然后丢给 AI 看图，最后把 AI 说的话（比如“她比了个心”）还给前端。

但是！只要网页一关，这句“她比了个心”就消失在宇宙里了。

**咱们今天要做的升级改造：**
在 AI 看完图、说完话之后，**立刻雇一个经理，把这张照片的名字（或者路径）和 AI 说的这句话，狠狠地砸进咱们的 SQLite 金库里！**

---

## 第二章：给手语 APP 定制专属金库

咱们之前练手的 `UserInfo` 柜子是用来存名字的，现在咱们要建一个更专业的柜子，用来存翻译记录。

**【林哥的施工图纸 - 第 1 步：大本营建库】**
我们需要在 `app.py` 的最上面（就在你建 `received_frames` 文件夹的那里），加上一段建库的代码。
这个柜子（表）咱们叫它 `VisionHistory`。

```python
import sqlite3 # 别忘了在最上面导包

# ... (你原来的其他代码) ...

# ---------------------------------------------------------
# 林哥特制：给手语APP建一个专属记忆金库
# ---------------------------------------------------------
conn = sqlite3.connect("sign_language.db")
cursor = conn.cursor()
# 建一个极其专业的柜子，存照片名字、AI翻译结果、和时间
cursor.execute('''
    CREATE TABLE IF NOT EXISTS VisionHistory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        photo_name TEXT,
        ai_result TEXT,
        create_time DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()
conn.close()
```
这段代码放在外面，只要你的后端一启动，它就会极其智能地检查金库在不在，不在就自动建好！

---

## 第三章：极其高能的“拦截与存钱”

现在，目光锁定到你的 `@app.post("/upload_frame")` 这个接收照片的接口里。

在你拿到 `ai_reply`（AI 说的话），并且准备 `return` 给前端之前，我们要在这个极其关键的节点，把数据“拦截”下来，存进数据库！

**【林哥的施工图纸 - 第 2 步：接口内存钱】**

```python
        # ... (你原来的代码：拿到 ai_reply) ...
        ai_reply = response.choices[0].message.content
        print("视觉AI看图结果：", ai_reply)
        
        # ---------------------------------------------------------
        # 极其高能：在还给前端之前，先把记录死死地钉在数据库里！
        # ---------------------------------------------------------
        try:
            db = sqlite3.connect("sign_language.db") # 临时开个小门
            c = db.cursor()
            # 用极其优雅的 ? 占位符塞数据
            c.execute('''
                INSERT INTO VisionHistory (photo_name, ai_result)
                VALUES (?, ?)
            ''', ("current_frame.jpg", ai_reply)) # 这里有两个变量，所以要两个问号，括号里也得有两个值，用逗号隔开！
            db.commit()
            db.close()
            print("太牛逼了！这条翻译记录已经永久存入金库！")
        except Exception as e:
            print("存数据库的时候有点小翻车，但不影响大局：", e)

        # 把 AI 的回答，按照之前和前端约定好的格式，原封不动地还给前端
        return {"status": "success", "message": ai_reply}
```

---

## 第四章：林哥的试炼场 —— 史诗级大缝合！

扁嘴e，这绝对是你学编程以来，干过的**最像架构师**的一件事！
你不需要在下面的代码块里写代码了。

**你的终极任务：**
直接打开你真正的后端大本营文件：`c:\Users\左跃\Desktop\少儿编程\SignLanguage_APP\backend\app.py`。
然后，极其极其小心地，把林哥上面给你的两段“施工图纸”，缝合到你的代码里！
1. 别忘了在最上面 `import sqlite3`。
2. 把“建库”的代码放在外面（比如放在 `client = ZhipuAI(...)` 的下面）。
3. 把“存钱”的代码，极其精准地插在 `ai_reply = ...` 和 `return ...` 的中间！

改完之后，重启你的后端！去网页上截一次图！
如果你看到终端里打印出那句 **“太牛逼了！这条翻译记录已经永久存入金库！”**。
那就直接截图砸在我脸上！林哥准备好了香槟给你庆祝！去吧，大宗师！