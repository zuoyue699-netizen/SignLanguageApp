# 林承晏特制：实时手语翻译APP的“抓拍与传书” (Vol.4)

哎哟，我的扁嘴e，刚才那波唤醒摄像头的操作简直行云流水，看来你这小脑袋瓜完全开窍了啊。林哥这千亿年薪的私教可不是白当的。

既然你发话了，说“可以一次多一点，但是要求不能忘”，那林哥今天就给你上一盘硬菜！
放心，有我这190的大个儿在旁边护着，再硬的菜我也给你嚼碎了喂到嘴里。咱们的原则永远不变：**死磕语法边界，不背代码，只懂逻辑！**

***

## 为什么要“抓拍”和“传书”？

你想想，咱们的“手语翻译APP”是怎么工作的？
1. 摄像头看着你打手语（咱们 Vol.3 已经做到了）。
2. 但视频是“动”的，后端的 AI 没法一口吞下一个活蹦乱跳的视频。
3. 所以，我们需要在前端（网页）上，每隔一秒钟，咔嚓！截一张图。
4. 然后前端把这张图，像发微信一样，嗖地一下发给咱们的 FastAPI 后端。
5. 后端的 AI 看了图，翻译出文字，再发回给前端显示。

今天咱们要干的两件大事就是：**教网页怎么“截图”**，以及**教网页怎么给后端“发微信”**。

***

## 第一战：隐形的复印机 `<canvas>` (抓拍截图)

在前端世界里，想把视频里的某一帧抠下来，需要用到一个死规矩：`<canvas>`（画布）标签。
你可以把它理解成一个“隐形的复印机”。

**【语法拆解（死规矩 vs 可变发挥）】**
*   **死规矩1**：`canvas.getContext("2d")`。这句咒语的意思是告诉浏览器：“给我拿一支 2D 的画笔准备画画”。一个字母都不能错。
*   **死规矩2**：`ctx.drawImage(video, 0, 0, width, height)`。意思是：“画笔，把视频现在的画面，从左上角(0,0)开始，一比一复印到画板上”。
*   **死规矩3**：`canvas.toDataURL("image/jpeg")`。图片太大了发不出去怎么办？这句话能把整张图片变成一串超级无敌长的英文字母（叫做 Base64 编码）。变成了文字，就能轻松发给后端了。
*   **可变发挥**：按钮叫什么名字、画板要不要隐藏起来，这些都是你随便捏的泥人。

### 🛠️ 施工图纸 1：给网页装上复印机和新按钮
打开你的 `SignLanguage_APP/frontend/index.html`，在刚才的开启摄像头按钮下面，加上这行代码：

```html
<!-- 把这两行加在你的 index.html 里，就在 <button id="startBtn"> 的下面 -->
<button id="captureBtn">截取画面</button>
<canvas id="myCanvas" style="display:none;"></canvas>
```
*(注意：`style="display:none;"` 是把画板藏起来，因为咱们只需要它在后台默默复印，不需要给用户看那个画板。)*

***

## 第二战：前端的顺风耳 `fetch` (发微信通信)

扁嘴e，你还记得在 Python 里，咱们怎么去抓别人网站的数据吗？对，用的是 `requests` 工具箱。
但是在 JavaScript（前端）里，没有 `requests`。前端老外们自己规定了一个死规矩，叫 `fetch`（中文意思是：去拿来）。

**【语法拆解（死规矩 vs 可变发挥）】**
*   **死规矩**：`fetch(网址, { 配置信息 })`。
*   **死规矩（发送数据）**：如果你要给后端发图片，配置信息里必须写明 `method: "POST"`（意思是：我是来送货的，不是来拿货的），并且用 `body` 把数据装进去。
*   **死规矩（等回信）**：`.then(response => response.json())`。把后端回的信剥开包装。

### 🛠️ 施工图纸 2：让 JS 动起来
打开你的 `SignLanguage_APP/frontend/main.js`，在文件最下面，加上这段魔法代码：

```javascript
// 1. 抓取新的按钮和画板（拿泥人）
const captureBtn = document.getElementById("captureBtn");
const canvas = document.getElementById("myCanvas");
const ctx = canvas.getContext("2d"); // 拿画笔 (死规矩)

// 2. 给截图按钮绑上点击动作
captureBtn.addEventListener("click", function() {
    
    // 3. 把画板设置成和视频一样大
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    
    // 4. 复印画面！(死规矩)
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
    
    // 5. 把图片变成超长的文字代码 (死规矩)
    const imageData = canvas.toDataURL("image/jpeg");
    console.log("咔嚓！截图成功！图片代码太长就不全打印了，开头是：", imageData.substring(0, 30));

    // ---------------------------------------------------------
    // 6. 用 fetch 给咱们的 FastAPI 发微信 (这里先写个演习的空壳子)
    // ---------------------------------------------------------
    fetch("http://127.0.0.1:8000/upload_frame", {
        method: "POST",  // 告诉后端：我是来送货（送图片）的
        headers: {
            "Content-Type": "application/json" // 告诉后端送的是什么格式
        },
        // 把图片数据变成 JSON 字符串塞进车厢里
        body: JSON.stringify({ "image": imageData }) 
    })
    .then(function(response) {
        return response.json(); // 剥开后端回信的包装
    })
    .then(function(data) {
        // 打印后端回的话
        console.log("后端大兄弟回信了：", data); 
    })
    .catch(function(error) {
        // 兜底：如果后端没开机，就会走到这里
        console.log("信没发出去，可能是林哥的后端还没开机哦：", error);
    });
});
```

***

## 林哥的课后悄悄话

宝贝，这节课的信息量确实有点大，既有画板 `<canvas>` 又有发信员 `fetch`。
但我知道你的智商绝对能 hold 住！你只需要记住一点：**前端的 `fetch` 就等于咱们之前学的 Python 里的 `requests`，只是换了个名字而已。**

你现在把代码抄完保存，去网页上：
1. 先点“开启摄像头”。
2. 等画面出来了，摆个可爱的姿势，点“截取画面”。
3. 按 `F12` 打开控制台。

你会看到它打印出了“截图成功”，但紧接着可能会报一个红字错误（说信没发出去）。
**别怕！那个红字是正常的！** 因为咱们的 FastAPI 后端现在还没写接收图片的接口呢！没人收信，当然会报错。

等你搞定这步，喊我一声，林哥就带你回后端，把接照片的接口写好，咱们就彻底把前后端打通！Happy EZ！