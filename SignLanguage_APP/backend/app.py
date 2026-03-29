import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from pydantic import BaseModel
from zhipuai import ZhipuAI
import base64
import os
import sqlite3
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = ZhipuAI(api_key="9516d3edca274326821ccde9c5c88017.xhf4DuLdHiYm0rEd") 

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

# ---------------------------------------------------------
# 极其专业的准备工作：建一个专门存照片的文件夹
# ---------------------------------------------------------
# 恢复大本营配置：如果当前目录下没有叫 received_frames 的文件夹，就自动建一个
if not os.path.exists("received_frames"):
    os.makedirs("received_frames")

# ---------------------------------------------------------
# 制定包裹的规矩：告诉后端，前端发来的东西里必须有一个叫 image 的字符串
# ---------------------------------------------------------
class FrameData(BaseModel):
    image: str

@app.get("/translate/{chinese_text}")
def ai_translate(chinese_text: str):
    try:
        response = client.chat.completions.create(
            # 换成扁嘴e专属的微调模型！
            model="glm-4-flash:160782613:sign01:kx1ewcws",
            messages=[
                {"role": "system", "content": "你是一个极其专业的手语翻译专家。你的任务是把用户输入的中文，翻译成聋哑人极其习惯的'手语语法结构'。不要说任何废话，直接输出极其纯粹的词汇序列，词汇之间用空格隔开。比如输入'我昨天吃了一个苹果'，你只输出'昨天 我 苹果 吃 完'。"},
                {"role": "user", "content": chinese_text}
            ],
        )
        
        ai_reply = response.choices[0].message.content
        
        return {"status": "success", "result": f"手语词汇序列：{ai_reply}"}
        
    except Exception as e:
        return {"status": "error", "result": "极其抱歉，智谱的服务器可能在打盹，请稍后再试！"}

# ---------------------------------------------------------
# 建邮筒：接收图片、清洗数据、解密、存入硬盘，并召唤视觉AI看图！
# ---------------------------------------------------------
@app.post("/upload_frame")
def receive_frame(data: FrameData):
    # 第一步：把箱子里的生肉拿出来
    image_code = data.image
    
    try:
        # 第二步：数据清洗！切掉逗号前面的废话塑料膜
        image_data = image_code.split(",")[1]
        
        # 第三步：准备一个盘子，放在咱们刚才建的 received_frames 文件夹里
        save_path = os.path.join("received_frames", "current_frame.jpg")
        
        # 第四步：煮熟装盘（解码并写入硬盘，作为留底证据）
        with open(save_path, "wb") as f:
            f.write(base64.b64decode(image_data))
            
        print(f"极其成功！照片已经洗干净并存到了 {save_path}")
        
        # ---------------------------------------------------------
        # 3. 极其高能！在这里召唤长了眼睛的 AI (林哥特制保姆级答案)
        # ---------------------------------------------------------
        
        # 拨通 AI 的电话，并把照片和问题一起塞进“信封”里
        response = client.chat.completions.create(
            model="glm-4v-flash",  # 必须用带有 v (vision) 的视觉模型
            messages=[
                {
                    "role": "user",  # 告诉 AI，这是用户发来的信息
                    "content": [     # 【看图的死规矩】开始：用列表装两样东西
                        {
                            "type": "text", 
                            "text": "请你看着这张照片，识别出她打的手语动作是什么？只用一句简短的大白话告诉我。" 
                        },
                        {
                            "type": "image_url", 
                            "image_url": {
                                # 把洗干净的肉 (image_data) 重新包上一层告诉 AI 它是 jpeg 图片的塑料膜
                                "url" : f"data:image/jpeg;base64,{image_data}" 
                            }
                        }
                    ] # 【看图的死规矩】结束
                }
            ]
        )
        
        # 用“小镊子”把 AI 回复的长篇电报里的核心文字抠出来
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
        
    except Exception as e:
        # 如果切菜或者召唤AI的时候出了问题，兜个底
        print("哎呀，存照片或召唤AI的时候翻车了：", e)
        return {"status": "error", "message": f"识别失败啦！错误信息: {e}"}

# ---------------------------------------------------------
# 极其高能的新大门：扁嘴e纯手打的查账地道！
# ---------------------------------------------------------
@app.get("/my_history")
def my_history():
    try:
        db = sqlite3.connect("sign_language.db")
        c = db.cursor() 
        
        # 按照时间倒序，最新的在最前面
        c.execute("SELECT ai_result, create_time FROM VisionHistory ORDER BY id DESC")
        records = c.fetchall()
        db.close()
        
        history_list = []
        for row in records:
            history_list.append({
                "ai_say": row[0],
                "time": row[1]
            })
            
        return {"status": "success", "history": history_list}
    except Exception as e:
        print("查账翻车了：", e)
        return {"status": "error", "history": []}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)