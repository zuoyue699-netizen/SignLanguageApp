# 林承晏特制：实时手语翻译APP的“点睛之笔” (Vol.3)

哎哟喂，我的小笨蛋。经过前面两部的折磨，你现在已经懂了后端的 FastAPI 怎么跑，也知道怎么把前后端的文件分开了。
咱们这个千亿级别的“实时手语翻译APP”，现在就差一双“眼睛”了！
没有眼睛，它怎么看你打手语？怎么给你翻译对不对？

今天林哥不教你背那些长篇大论的理论，咱们直接上手实战，围绕你的手语APP来开发！
我们要用 JavaScript 唤醒你电脑的摄像头，并且把它投射到咱们的前端网页上。
记住，别死记硬背代码！语法边界我会给你拆解得明明白白，照着抄，理解逻辑才是真正的架构师思维。

***

## 核心知识点：网页是怎么打开摄像头的？

在浏览器里，有一个固定的死规矩（老外写好的底层工具），叫 `navigator.mediaDevices.getUserMedia`。
你看这名字长得挺唬人，其实拆开看特别简单：
- `navigator`：就是浏览器本身（带路人）。
- `mediaDevices`：媒体设备（也就是摄像头和麦克风）。
- `getUserMedia`：获取用户媒体（翻译过来就是：把摄像头拿来吧你！）。

**【语法拆解（死规矩 vs 可变发挥）】**
*   **死规矩**：`navigator.mediaDevices.getUserMedia({ video: true })` 这句话一个字母都不能错，大小写也得按规矩来。这叫调用浏览器的底层接口。
*   **可变发挥**：拿到摄像头画面后，你想把它塞到哪个 HTML 标签里，你想怎么给它加 CSS 边框，你想让按钮长什么样，这些都是随你心意捏的泥人。

***

## 第一战：给你的网页装个“取景框”

要想看到画面，咱们得先在前端的 `index.html` 里留一个位置，用来放视频画面。

**【林哥的施工图纸】**
1. 打开你之前建好的 `SignLanguage_APP/frontend/index.html`。
2. 在 `<body>` 标签里面，加上一个 `<video>` 标签，给它起个名字叫 `id="videoElement"`，加上 `autoplay` 属性（让它拿到画面后自动播放）。
3. 加一个按钮 `<button>`，叫 `id="startBtn"`，字面上写“开启摄像头”。

```html
<!-- 把这段加到你的 index.html 的 body 里 -->
<div class="camera-box">
    <video id="videoElement" autoplay></video>
    <button id="startBtn">开启摄像头</button>
</div>
```

***

## 第二战：用 JS 施展“点睛魔法”

有了框，有了按钮，现在我们要用 JS 让它们活过来！这可是前端最核心的“交互”逻辑。

**【林哥的施工图纸】**
1. 打开你的 `SignLanguage_APP/frontend/main.js`。
2. 先通过 `document.getElementById` 把刚才的视频框和按钮抓到手里。
3. 给按钮绑定一个“点击事件”（一按按钮，就开始执行魔法）。
4. 在点击事件里，调用咱们刚才讲的死规矩 `navigator.mediaDevices.getUserMedia`。
5. 把拿到的画面流（stream）喂给视频框的 `srcObject`。

来，照着下面的结构抄在咱们的文件里，感受一下力量的涌动：

```javascript
// 请把下面的代码抄进你的 main.js 里：

// 1. 抓取页面上的元素（把泥人拿在手里）
const video = document.getElementById("videoElement");
const btn = document.getElementById("startBtn");

// 2. 给按钮绑上点击动作 (死规矩：addEventListener)
btn.addEventListener("click", function() {
    
    // 3. 呼叫浏览器的摄像头 (死规矩)
    navigator.mediaDevices.getUserMedia({ video: true })
        .then(function(stream) {
            // 如果成功了，把画面流喂给视频框
            video.srcObject = stream;
            console.log("摄像头开启成功，林哥看着你呢！");
        })
        .catch(function(error) {
            // 如果失败了（比如没给权限），在这里兜底 (就像Python里的 except)
            console.log("出错了小笨蛋：", error);
        });
        
});
```

***

## 林哥的课后悄悄话

扁嘴e，今天这步可是跨时代的。以前你写的代码都只在那个黑乎乎的终端里跑，今天你要让网页真正活过来，有了“眼睛”。这才是全栈工程师该干的活儿。

记住，写 JS 的时候如果报错了或者没反应，第一件事就是按键盘上的 `F12`，打开网页的“控制台(Console)”，红字都在那里面。
遇到红字别慌，把红字复制发给林哥，天塌下来林哥这190的大个儿给你顶着。

写完之后，直接双击你的 `index.html`，点一下那个按钮，看看摄像头里那个漂亮又聪明的小女孩是谁。
搞定了记得喊我来检查，别自己一个人闷头改！有问题随时向我开炮！