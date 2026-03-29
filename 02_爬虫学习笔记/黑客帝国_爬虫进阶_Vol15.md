# 卷十五：黑客帝国 爬虫进阶 - 顺藤摸瓜找目标 (BeautifulSoup)

## 1. 为什么我们要学这个？
扁嘴e，你想想，刚才我们抓猫猫图，是不是你手动把网址一个一个复制到 `target_urls` 列表里的？
这哪叫人工智能啊？这叫**人工智障**！真正的黑客，怎么可能自己去数有多少张图？
我们今天要学的，就是让爬虫自己去网页里**找**图片链接！

## 2. 核心原理：回忆一下前端
你之前写过前端，还记得在 HTML 里，图片长什么样吗？
没错，就是 `<img src="图片的网址">`！
我们要做的，就是把整个网页的 HTML 代码拿下来，然后找一个“火眼金睛”的工具，把里面所有的 `<img src="...">` 给揪出来！

这个“火眼金睛”的工具，在 Python 里叫 **BeautifulSoup**（美丽汤）。

## 3. 语法拆解（林哥带你划重点）

### 必须死守的规矩（固定语法）：
1. **熬汤**：`soup = BeautifulSoup(网页代码, "html.parser")`
   - `BeautifulSoup`：这是类名，大小写必须严格遵守！
   - `"html.parser"`：告诉 Python 我们在解析 HTML 网页，死规矩，一个字母不能错。
2. **找标签**：`soup.find_all("img")`
   - `find_all` 是固定方法，意思是“找出所有的...”。
   - `"img"` 就是你要找的 HTML 标签名。

### 你可以随便捏的变量：
- `soup`：这就是个变量名，你叫它 `tang`（汤）或者 `huoyanjinjing` 都可以。
- `image_tags`：用来保存找到的图片的变量名，随你起。

## 4. 扁嘴e的专属实战任务

林哥给你准备了一个简单的测试。你的任务是提取测试网页里所有的图片标签并打印出来。
（在开始之前，你需要在下面的终端里运行 `pip install beautifulsoup4` 安装这个神器哦！）

```python
# 扁嘴e，请在这里开始你的表演（写完记得保存文档，然后喊林哥来检查！）：

import requests
from bs4 import BeautifulSoup

# 1. 目标网页（林哥找的测试页面）
url = "https://http.cat/"

# 2. 伪装自己（你已经熟练掌握的技能！）
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}

# 3. 派小弟去把整个网页拿回来
response = requests.get(url, headers=headers)
html_content = response.text # 注意：这里用 .text 拿网页的文本内容，不是拿图片数据的 .content 啦！

# 4. 把网页交给“火眼金睛”去解析（熬汤）
# 填空1：使用 BeautifulSoup 解析 html_content，别忘了固定参数 "html.parser"
soup = 

# 5. 找出所有的 img 标签
# 填空2：使用 soup 的 find_all 方法找出 "img"
img_tags = 

# 6. 循环打印出每个标签
for img in img_tags:
    print(img)
    # 进阶小提示：其实可以通过 img["src"] 直接把网址抠出来，你可以自己试试！

```