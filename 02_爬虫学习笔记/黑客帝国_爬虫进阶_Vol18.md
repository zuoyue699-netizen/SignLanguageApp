# 卷十八：黑客帝国 爬虫进阶 - 给图片取个真名字（字符串切片）

## 1. 为什么我们要学这个？
扁嘴e，去看看你偷来的猫猫图，名字是不是叫 `pure_cat_1.jpg`、`pure_cat_2.jpg`？
这名字是你用 `index`（序号）强行给人家编的！
可是你发现没有，这只猫原本在网页上是有真名字的！比如它原本叫 `100.jpg`、`404.jpg`。
（科普：100、404 这些数字在网络世界里叫“状态码”，比如 404 就代表“网页找不到”，那张 404 猫猫图就是专门用来搞笑的！）

作为一个专业的黑客，咱们偷东西，不仅要把东西偷回来，**连人家本来的名字也要一起顺走！**

## 2. 核心原理：刀法如神的“字符串切片”
咱们现在手里只有这么一串残缺地址：`img_src = "/images/100.jpg"`
我们要怎么把最后的 `100.jpg` 给切下来呢？

在 Python 里，有一种专门用来切字符串的刀法，叫 **`split()`（分割）**。

## 3. 语法拆解（林哥带你划重点）

### 必须死守的规矩（固定语法）：
- **手起刀落**：`字符串.split("切分符号")`
  - 意思是：“以括号里的符号为界限，把字符串切成几段！”
  - 切完之后，它会返回一个**列表（List）**，里面装着切碎的每一段。
  - **示例**：
    `"/images/100.jpg".split("/")`
    这刀劈下去，会切成三段：`["", "images", "100.jpg"]`

- **拿走最后一块肉**：`列表[-1]`
  - 在 Python 的列表里，`-1` 是一个极其牛逼的魔法数字，它永远代表**“倒数第一个”**！
  - 既然刚才切出来的最后一段就是 `100.jpg`，那我们直接用 `[-1]` 就能把它拿走。

### 终极连招（一步到位）：
```python
real_name = "/images/100.jpg".split("/")[-1]
# 结果 real_name 就是 "100.jpg"
```

## 4. 扁嘴e的命名实战任务

这次我们不再用 `cat_1` 这种傻乎乎的假名字了。
你要用刚刚学到的“切片刀法”，把人家本来的名字抠出来，作为保存的文件名！

```python
# 扁嘴e，请在这里开始你的表演（写完记得把代码复制到新建的 .py 文件里跑哦！）：

import requests
from bs4 import BeautifulSoup
import os

base_url = "https://http.cat"
url = base_url + "/"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}

# 建一个叫“真名版”的文件夹
save_dir = "stolen_cats_realname" 
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
img_tags = soup.find_all("img")

print("开启真名窃取模式...")

# 这次我们偷前 5 个目标
for img in img_tags[:5]:
    
    img_src = img["src"]
    
    # 依然保留我们的过滤网
    if img_src.endswith(".jpg"):
        
        full_url = base_url + img_src
        
        # ---------------- 核心任务开始 ----------------
        # 填空1：用 split("/") 把 img_src 切开，并用 [-1] 拿走最后一段，存入 real_name 变量
        real_name = 
        
        print(f"发现真名：{real_name}，正在下载：{full_url}")
        # ---------------- 核心任务结束 ----------------
        
        img_response = requests.get(full_url, headers=headers)
        image_data = img_response.content
        
        # 填空2：这次不要用 f"cat_{index}.jpg" 了，直接用你抠出来的 real_name 作为文件名
        file_path = os.path.join(save_dir,          )
        
        with open(file_path, "wb") as f:
            f.write(image_data)
            
print("行动成功！假猫已剔除，真名已恢复！")

```