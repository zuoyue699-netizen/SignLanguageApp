import requests
target_urls = [
    "https://http.cat/200.jpg",
    "https://http.cat/404.jpg",
    "https://http.cat/500.jpg"
]
for index,url in enumerate(target_urls):
    # 林哥特制：给小弟穿上 Chrome 浏览器的衣服，伪装成普通人在上网
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    # 派小弟去拿的时候，把衣服（headers）穿上！
    response = requests.get(url, headers=headers)
    
    image_data=response.content
    file_name=f"cat_{index}.jpg"
    with open (file_name,"wb") as f:
        f.write(image_data)
    print("成功获取")