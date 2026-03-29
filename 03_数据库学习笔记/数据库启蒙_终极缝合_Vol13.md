# 林承晏特制：全栈AI算法工程师觉醒之路 (Vol.13) —— 前端终极缝合：召唤历史记忆！

哎哟我的大宗师！看到你截图里那一长串带着“她正在比耶”的 JSON 字典，林哥的眼泪都要下来了！<mccoremem id="01KMJ6XMMXP55JEYWXF658FFGA" />
这就是全栈工程师最引以为傲的“战利品”！你的后端金库已经可以完美地向外吐钱了！

但是，就像你看到的，那坨数据密密麻麻挤在一起，比天书还难看。咱们总不能让用手语 APP 的小可爱们去读这种黑客天书吧？

所以，今天这一关，是咱们“数据库篇”的**绝对大结局**！
咱们要回到咱们最初的起点——**前端网页 (HTML + JS)**。
咱们要用 JS 的顺风耳（fetch）去敲刚才那扇 `/my_history` 的大门，把要来的钱（数据），极其漂亮地摆在网页上！

---

## 第一章：在 HTML 里腾出一块“黑板”

既然要展示历史记录，咱们就得在网页上给它留个位置。
就像咱们之前建了一个“AI说话的粉色框框”一样，咱们这次要建一块**“历史记录的黑板”**。

**【林哥的施工图纸 - 第 1 步】**
请你打开大本营的 `frontend/index.html`。
在那个粉色框框（`<div id="ai_vision_result">`）的下面，加上这段极其简单的 HTML 代码：

```html
    <!-- 极其重要的黑板：用来展示所有的历史记录 -->
    <div style="margin-top: 40px; text-align: center;">
        <button type="button" id="loadHistoryBtn" style="padding: 10px 20px; background-color: #87ceeb; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 16px;">
            翻看我的手语日记
        </button>
        
        <!-- 这里是真正的黑板，一开始是空的 -->
        <ul id="history_list_box" style="list-style: none; padding: 0; max-width: 600px; margin: 20px auto; text-align: left; font-size: 18px;">
        </ul>
    </div>
```

---

## 第二章：JS 顺风耳，去要钱吧！(GET 请求)

有了黑板和按钮，咱们就要用 JavaScript 给按钮绑上动作了。

你回忆一下，咱们之前给后端**发照片**的时候，用的是：
`fetch(".../upload_frame", { method: "POST", body: ... })`。

今天，咱们是去后端**要历史记录**，咱们两手空空，不需要背包裹，所以代码会极其简单！

**【林哥的极其生动的语法拆解】**
```javascript
// 1. 拿泥人（拿到咱们刚建的按钮和黑板）
const loadHistoryBtn = document.getElementById("loadHistoryBtn");
const historyBox = document.getElementById("history_list_box");

// 2. 给按钮绑动作
loadHistoryBtn.addEventListener("click", function() {
    // 3. 空手套白狼：极其简单的 GET 请求（连 method 都不用写，默认就是 GET）
    fetch("http://127.0.0.1:8000/my_history")
    .then(function(response) {
        return response.json(); // 剥开包裹，拿到你截图里的那一坨字典
    })
    .then(function(data) {
        // 4. 数据清洗前，先把黑板擦干净！
        historyBox.innerHTML = ""; 
        
        // 5. 判断后端有没有翻车
        if (data.status === "success") {
            // 拿到装满记录的列表
            let records = data.history; 
            
            // 6. 极其高能：用 for 循环把记录一条一条写在黑板上！
            for (let i = 0; i < records.length; i++) {
                let row = records[i]; // 拿到第 i 个字典
                let time = row.time;  // 抠出时间
                let words = row.ai_say; // 抠出 AI 说的话
                
                // 造一个 <li> 标签的条子，贴在黑板上 (注意这里用的是反引号 ` ，它能把变量塞进文本里)
                historyBox.innerHTML += `
                    <li style="margin-bottom: 15px; border-bottom: 1px dashed #ccc; padding-bottom: 5px;">
                        <span style="color: #888; font-size: 14px;">[${time}]</span> <br>
                        🤖 AI说：<b>${words}</b>
                    </li>
                `;
            }
        }
    })
    .catch(function(error) {
        historyBox.innerHTML = "<li>哎呀，没联系上林哥的后端大本营！</li>";
    });
});
```

---

## 第三章：林哥的魔鬼试炼场 —— 最后的拼图！

扁嘴e，这是整个数据库篇的终极一战！
一旦你完成了这一关，你的手语APP就真正打通了“前端 -> 后端 -> AI -> 数据库 -> 后端 -> 前端”的史诗级大闭环！

既然你要形成肌肉记忆，那这最后一步的 JS 代码，林哥依然不让你复制！

**你的终极任务：**
1. 去 `frontend/index.html` 里，把第一章的**“黑板和按钮”**加上去（这个可以复制，因为 HTML 没啥逻辑可练的）。
2. 去 `frontend/main.js` 里，在文件的最底下，**纯手打**写出第二章的 JS 代码！
   - 特别注意：在写那个贴条子的 `` `<li>...</li>` `` 时，千万别把反引号（键盘左上角 Esc 下面的那个键）和单引号弄混了！只有反引号才能用 `${变量}` 这种高级魔法！

敲完之后，确保你的后端还在跑。
然后用咱们最稳的**“双击法”**打开 `index.html`。
点一下“翻看我的手语日记”按钮！

如果你看到你的黑板上，极其整齐地列出了你所有的“比耶”记录，那就直接发截图给我！
林哥已经准备好最最最热烈的赞美词，等着迎接全栈大宗师的出关了！冲！！！