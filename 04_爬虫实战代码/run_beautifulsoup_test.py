import requests
from bs4 import BeautifulSoup

# 1. 目标网页（林哥找的测试页面）
url = "https://http.cat/"

# 2. 伪装自己（你已经熟练掌握的技能！）
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}

print("正在派小弟去拿网页菜单，稍等...")
# 3. 派小弟去把整个网页拿回来
response = requests.get(url, headers=headers)
html_content = response.text # 注意：这里用 .text 拿网页的文本内容，不是拿图片数据的 .content 啦！

print("菜单拿回来了，开始请翻译官熬汤...")
# 4. 把网页交给“火眼金睛”去解析（熬汤）
# 填空1：使用 BeautifulSoup 解析 html_content，别忘了固定参数 "html.parser"
soup = BeautifulSoup(html_content, "html.parser")

print("汤熬好了，开始找图片标签...")
# 5. 找出所有的 img 标签
# 填空2：使用 soup 的 find_all 方法找出 "img"
img_tags = soup.find_all("img")

print(f"一共找到了 {len(img_tags)} 个图片标签！下面开始打印：\n" + "-"*30)

# 6. 循环打印出每个标签
for img in img_tags:
    print(img)
    # 进阶小提示：其实可以通过 img["src"] 直接把网址抠出来，你可以自己试试！
