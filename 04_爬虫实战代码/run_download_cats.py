import requests
from bs4 import BeautifulSoup
import os

# 1. 准备工作
base_url = "https://http.cat" # 基础网址
url = base_url + "/"          # 目标网页网址
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}

# 创建一个专门装偷来图片的文件夹
save_dir = "stolen_cats"
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# 2. 拿菜单，熬汤，找标签
print("正在侦察敌情...")
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
img_tags = soup.find_all("img")

print(f"发现 {len(img_tags)} 个目标！准备行动（先偷前5个试试水）...\n" + "-"*30)

# 3. 终极循环：抠地址 -> 拼接 -> 下载
for index, img in enumerate(img_tags[:5]):
    
    # 从 img 标签里抠出 src 属性的值
    img_src = img["src"]
    
    # 把 base_url 和抠出来的 img_src 拼接成完整的网址
    full_url = base_url + img_src
    
    print(f"正在偷取第 {index+1} 张：{full_url}")
    
    # 派小弟去下载图片数据
    img_response = requests.get(full_url, headers=headers)
    image_data = img_response.content
    
    # 拼接保存的文件名
    file_name = f"cat_{index}.jpg"
    file_path = os.path.join(save_dir, file_name)
    
    # 写入文件
    with open(file_path, "wb") as f:
        f.write(image_data)
        
    print(f"  -> 成功存入: {file_path}")
    
print("-"*30 + "\n行动成功！快去 stolen_cats 文件夹里看看你的战利品！")
