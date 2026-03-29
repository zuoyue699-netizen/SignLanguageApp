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
    if img_src.endswith(".jpg"):
        
        # 既然它是真猫，那咱们就继续！
        full_url = base_url + img_src
        print(f"确认是真猫！正在偷取：{full_url}")
        
        img_response = requests.get(full_url, headers=headers)
        image_data = img_response.content
        
        file_name = f"pure_cat_{index}.jpg"
        file_path = os.path.join(save_dir, file_name)
        
        # 填空2：把数据写进文件（千万别再给变量加引号了哦！）
        with open(file_path, "wb") as f:
            f.write(image_data)
            
print("行动成功！假猫已经被全部剔除！")
