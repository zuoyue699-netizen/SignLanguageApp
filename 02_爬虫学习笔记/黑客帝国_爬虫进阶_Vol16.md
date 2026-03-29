# 卷十六：黑客帝国 爬虫进阶 - 连环偷窃案最终章 (批量下载)

## 1. 我们的目标

在上一步，我们的“火眼金睛”已经找出了 84 个 `<img ...>` 标签。
但标签只是“菜名”，里面那一小段 `src="/images/100.jpg"` 才是真正的图片地址。
今天，我们要把这 84 个地址全抠出来，然后派小弟去批量下载！这才是真正的黑客手段！

## 2. 核心难点：残缺的地址

你仔细看打印出来的标签，它的地址是这样的：
`src="/images/100.jpg"`

发现问题了吗？它没有 `https://http.cat` 这个开头！
如果派小弟直接去请求 `/images/100.jpg`，小弟会迷路的，他不知道去哪个网站找。
所以，**我们必须把残缺的地址，和原本的网站地址拼接起来，变成完整的地址！**

## 3. 语法拆解（林哥带你划重点）

### 必须死守的规矩（固定语法）：

1. **抠属性**：`img["src"]`
   - `img` 是你循环里的那个变量（代表一个图片标签）。
   - `["src"]` 是死规矩，意思是“把这个标签里的 src 属性的值给我抠出来”。注意要带方括号和引号！
2. **拼接网址**：
   - 基础网址：`base_url = "https://http.cat"`
   - 残缺地址：`img_src = "/images/100.jpg"`
   - 完整网址：`full_url = base_url + img_src` （在 Python 里，两个字符串可以用 `+` 号直接连起来！）

### 你可以随便捏的变量：

- `base_url`、`img_src`、`full_url` 这些都是林哥起的名字，你叫它们 `wangzhi_tou`、`canque_dizhi`、`wanzheng_dizhi` 也可以。

## 4. 扁嘴e的终极实战任务

林哥已经把前期的准备工作写好了，剩下的核心“抠图”和“下载”逻辑，交给你来完成！
（友情提示：为了不让你的电脑一下子下载 84 张图卡死，林哥在代码里加了一个小限制，咱们先偷前 5 张试试水！）

```python
# 扁嘴e，请在这里开始你的表演（写完记得保存文档，然后喊林哥来检查！）：

import requests
from bs4 import BeautifulSoup
import os

# 1. 准备工作
base_url = "https://http.cat" # 基础网址
url = base_url + "/"          # 目标网页网址
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}

# 创建一个专门装偷来图片的文件夹（这可是你学过的 os 模块哦！）
save_dir = "stolen_cats"
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# 2. 拿菜单，熬汤，找标签（这些你都已经熟练掌握啦！）
print("正在侦察敌情...")
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
img_tags = soup.find_all("img")

print(f"发现 {len(img_tags)} 个目标！准备行动（先偷前5个试试水）...")

# 3. 终极循环：抠地址 -> 拼接 -> 下载
# 注意：img_tags[:5] 意思是只取列表里的前 5 个，防止一下子下太多卡死
for index, img in enumerate(img_tags[:5]):
    
    # 填空1：从 img 标签里抠出 src 属性的值
    img_src ="/images/{index}.jpg"
    
    # 填空2：把 base_url 和抠出来的 img_src 拼接成完整的网址
    full_url =base_full+img_src 
    
    print(f"正在偷取第 {index+1} 张：{full_url}")
    
    # 派小弟去下载图片数据
    img_response = requests.get(full_url, headers=headers)
    image_data = img_response.content
    
    # 拼接保存的文件名（注意这次要保存在 stolen_cats 文件夹里哦）
    # 这里用到了 os.path.join，林哥直接给你写好了，注意看！
    file_name = f"cat_{index}.jpg"
    file_path = os.path.join(save_dir, file_name)
    
    # 填空3：用 with open 把 image_data 写入到 file_path 中（别忘了 "wb" 模式！）
    # 这可是你第一次学的爬虫基础，回忆一下！
    with open("image_data","wb") as file_path:    
print("行动成功！快去 stolen_cats 文件夹里看看你的战利品！")

```

