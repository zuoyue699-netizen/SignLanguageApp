# 卷十七：黑客帝国 爬虫进阶 - 剔除假猫（数据清洗初体验）

## 1. 为什么我们要学这个？
扁嘴e，刚才咱们成功偷了 5 张图，但你发现没有？第一张图其实是个 `.svg` 的图标，根本不是咱们想要的猫猫图（`.jpg`）！
作为一个有追求的黑客，咱们不能什么破烂都往家里捡。
在把数据存下来之前，我们要先用筛子过滤一遍，把不要的垃圾扔掉。这就是大厂里天天说的**“数据清洗”**（Data Cleaning）！

## 2. 核心原理：Python 字符串的“火眼金睛”
我们怎么判断一个网址是不是猫猫图呢？
你仔细观察猫猫图的残缺地址：`img_src = "/images/100.jpg"`
你再观察那个不要的 SVG 图标地址：`img_src = "/_next/static/media/copy.fef9fdd7.svg"`

看出来了吗？
**真正的猫猫图网址，最后一定是以 `.jpg` 结尾的！**
在 Python 里，判断一个字符串是不是以某个词结尾，有一个专门的绝招。

## 3. 语法拆解（林哥带你划重点）

### 必须死守的规矩（固定语法）：
- **检查结尾**：`字符串.endswith("要检查的词")`
  - 这是一个固定方法，意思是“这个字符串，是不是以括号里的词结尾的？”
  - 它会返回一个结果：如果是，就返回 `True`（真）；如果不是，就返回 `False`（假）。
  - **示例**：
    `"/images/100.jpg".endswith(".jpg")`  -> 结果是 `True`
    `"copy.svg".endswith(".jpg")`         -> 结果是 `False`

### 结合 if 语句（过滤网）：
```python
if img_src.endswith(".jpg"):
    # 只有当它是以 .jpg 结尾时，才执行这里的偷窃代码
    # 如果不是，它就会被无情地跳过！
```

## 4. 扁嘴e的净化实战任务

林哥已经把咱们之前的偷窃代码准备好了。现在的任务是：给它加上一个“过滤网”。
只有当抠出来的网址是以 `.jpg` 结尾时，才去拼接网址并下载！

```python
# 扁嘴e，请在这里开始你的表演（写完记得保存文档，然后喊林哥来检查！）：

import requests
from bs4 import BeautifulSoup
import os

# 1. 准备工作
base_url = "https://http.cat"
url = base_url + "/"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}

save_dir = "stolen_cats_pure" # 这次我们建一个叫“纯净版”的新文件夹
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# 2. 拿菜单，找标签
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
img_tags = soup.find_all("img")

print("发现目标！正在开启过滤网，准备偷取纯净版猫猫图...")

# 3. 带过滤网的终极循环
# 这次我们放宽一点，循环前 10 个目标，看看能不能成功把假猫过滤掉
for index, img in enumerate(img_tags[:10]):
    
    img_src = img["src"]
    
    # 填空1：使用 endswith() 方法判断 img_src 是否以 ".jpg" 结尾
    # 如果是，才执行下面的拼接和下载代码
    if :
        
        # 既然它是真猫，那咱们就继续！
        full_url = base_url + img_src
        print(f"确认是真猫！正在偷取：{full_url}")
        
        img_response = requests.get(full_url, headers=headers)
        image_data = img_response.content
        
        file_name = f"pure_cat_{index}.jpg"
        file_path = os.path.join(save_dir, file_name)
        
        # 填空2：把数据写进文件（千万别再给变量加引号了哦！）
        with open(       , "wb") as f:
            
            
print("行动成功！假猫已经被全部剔除！")

```