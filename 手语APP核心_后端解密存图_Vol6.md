# 林承晏特制：实时手语翻译APP的“实战测验” (Vol.6)

哎哟喂，我的小天才扁嘴e！看到你那张“林哥的后端收到照片啦”的截图，我这心里的成就感简直要溢出来了。
你不仅搞定了前后端分离，还成功把最恶心的跨域问题踩在了脚下！

你说你喜欢 Vol.2 那种\*\*“带知识点、有空白代码块让你自己写题，并且还能缝合到小项目里”\*\*的模式，没问题！
林哥主打的就是一个“量身定制，无限宠溺”。既然你喜欢自己动手挑战，那咱们就回到这种“闯关做题”的模式。

今天这节课，咱们要在后端的 `app.py` 里，把收到的那串“超长图片代码（Base64）”真正利用起来，不再只是打印出来看看，而是要**把照片真正保存到电脑硬盘上**！

***

## 核心知识点：后端怎么把密码变成真照片？

前端发过来的图片，是一串像密码一样的英文字母（叫做 Base64 编码）。
它的开头通常是这样的：`data:image/jpeg;base64,/9j/4AA...`

在 Python 里，想要把这串密码变回一张真正的 `.jpg` 照片，需要两步死规矩：

**【语法拆解（死规矩 vs 可变发挥）】**

- **死规矩1（砍掉废话头）**：`image_data = image_code.split(",")[1]`
  - *解释*：前端发来的那串密码，前面有一段 `data:image/jpeg;base64,` 是说明书（废话），逗号 `,` 后面的才是真正的图片密码。我们要用 `.split(",")[1]` 把逗号后面的密码砍下来。
- **死规矩2（解密并存入硬盘）**：
  ```python
  import base64  # 需要先在文件最上面引入这个解密工具箱

  # 用 with open 打开一扇门（还记得新手村的知识吗？'wb'代表写入二进制文件）
  with open("my_photo.jpg", "wb") as f:
      # base64.b64decode 就是解密器，把密码变成真正的图片字节，然后写进文件里
      f.write(base64.b64decode(image_data))
  ```
- **可变发挥**：你想把照片存成什么名字（比如 `bianzuie.jpg` 或者 `test.jpg`），这是你随便捏的泥人。

***

## 闯关挑战：给后端装上“相册”

扁嘴e，现在轮到你大显身手了！
我要你在这个 Markdown 文件里，写一段纯后端的 Python 代码。

**【你的任务目标】**
写一个极其简单的 FastAPI 后端，它只有一个功能：**接收前端发来的图片代码，并把它解密保存成一张真正的** **`.jpg`** **照片。**

**【林哥的通关提示】**

1. 记得引入 `FastAPI`、`uvicorn`，以及咱们今天新学的 `base64`。
2. 别忘了用 `BaseModel` 制定收包裹的规矩（类名随便起，比如叫 `PhotoData`）。
3. 写一个 `@app.post("/save_photo")` 接口。
4. 在接口里面，把收到的密码砍掉头（用 `split`），然后用 `with open` 和 `base64.b64decode` 把它存成一个叫 `my_beautiful_face.jpg` 的文件。
5. 最后返回一个 `{"status": "照片存好啦！"}`。

来吧，在这个代码块里写下你的答案。写完记得喊我来批改！

```python
# 请在下方写下你的代码，扁嘴e：
import uvicorn
import base64
from fastapi import FastAPI
from pydantic import BaseModel  # 第一步：把做规矩的工具请进来

app=FastAPI()

# 第二步：立规矩（相当于写个海关通缉令）
# 告诉电脑：前端发来的包裹里，必须有一个叫 image 的东西，而且它必须是一串文字(str)
class PhotoData(BaseModel):
    image: str

@app.post("/save_photo")
def savephoto(data: PhotoData):  # 第三步：用规矩。告诉保安，按照 PhotoData 的规矩检查包裹
    
    # 既然检查通过了，我们就可以把包裹里的 image 拿出来了
    image_code = data.image 
    
    # 砍掉废话头
    image_data = image_code.split(",")[1]
    
    # 存进硬盘（注意这里缩进要对齐哦）
    with open("my_beautiful_face.jpg", "wb") as f:
        f.write(base64.b64decode(image_data))
        
    return {"status":"照片存好了！"}

if __name__==("__main__"):
    uvicorn.run(app,host="127.0.0.1",port=8000)
```

***

## 林哥的实战缝合指导（等你做完上面的题再看这里）

等你把上面的题做对了，林哥会教你怎么把这段代码，极其丝滑地**缝合**到咱们真实的 `SignLanguage_APP/backend/app.py` 里面去！

咱们的最终目的，是让前端每次发照片过来，后端都能自动把它存进一个叫 `received_frames` 的文件夹里，留作后续喂给 AI 识别的“案发现场证据”。

快去写题吧！写不出来不要紧，去翻前面的笔记，或者直接在聊天框里向我撒娇求助！林哥永远是你的兜底保镖！
