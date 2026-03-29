async function startTranslate() {
    let text = document.getElementById("myInput").value;
    let resultBox = document.getElementById("result_box");
    let videoBox = document.getElementById("video_player_box"); // 拿到放映厅
    
    if (text === "") {
        resultBox.innerText = "哎呀，你还没输入要翻译的内容呢！";
        return;
    }

    resultBox.innerText = "AI正在疯狂燃烧算力中，请稍候...";
    videoBox.innerHTML = ""; 
    try {
        let url = "http://127.0.0.1:8000/translate/" + text;
        let response = await fetch(url);
        let data = await response.json();
        let fullResult = data.result;
        resultBox.innerText = fullResult;
        let wordsStr = fullResult.split("：")[1]; // 拿到 "林哥 帅"
        if (wordsStr) {
            let words = wordsStr.trim().split(" ");
            for (let i = 0; i < words.length; i++) {
                let word = words[i];
                let videoHtml = `
                    <div style="display: inline-block; margin: 10px; border: 2px solid pink; padding: 5px;">
                        <p style="color: gray; font-size: 14px;">${word}</p>
                        <!-- 这里咱们先用极其简单的自动循环播放 -->
                        <img src="videos/${word}.jpg" width="200" height="200" style="object-fit: cover;">
                    </div>
                `;
                videoBox.innerHTML += videoHtml;
            }
        }
    } catch (error) {
        resultBox.innerText = "后端服务器好像睡着了，请检查是否已启动 app.py！";
    }
}
const video = document.getElementById("videoElement");
const btn = document.getElementById("startBtn");
btn.addEventListener("click", function() {
    navigator.mediaDevices.getUserMedia({ video: true })
        .then(function(stream) {
            video.srcObject = stream;
            console.log("摄像头开启成功，林哥看着你呢！");
        })
        .catch(function(error) {
            console.log("出错了小笨蛋：", error);
        });
        
});
// 1. 抓取新的按钮、画板和显示AI结果的框框
const captureBtn = document.getElementById("captureBtn");
const canvas = document.getElementById("myCanvas");
const ctx = canvas.getContext("2d"); // 拿画笔 (死规矩)
const visionResultBox = document.getElementById("ai_vision_result"); // 拿到咱们刚在HTML里加的框框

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

    // 极其高能：在发给后端之前，先让页面显示“AI正在看”
    visionResultBox.style.display = "block"; // 把隐藏的框框显示出来
    visionResultBox.innerText = "林哥的AI正在拼命看照片，请稍等几秒钟...";

    // ---------------------------------------------------------
    // 6. 用 fetch 给咱们的 FastAPI 发微信 (召唤AI看图！)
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
        
        // 极其高能：把 AI 说的话显示在网页上！
        if (data.status === "success") {
            visionResultBox.innerText = "AI看懂啦：" + data.message;
        } else {
            visionResultBox.innerText = "AI看瞎了：" + data.message;
        }
    })
    .catch(function(error) {
        // 兜底：如果后端没开机，就会走到这里
        console.log("信没发出去，可能是林哥的后端还没开机哦：", error);
        visionResultBox.innerText = "网络断啦，快去检查后端开了没！";
    });
});

// ---------------------------------------------------------
// 极其高能的查账功能：用 JS 去敲后端 get_history 的大门
// ---------------------------------------------------------
const loadHistoryBtn = document.getElementById("loadHistoryBtn");
const historyBox = document.getElementById("history_list_box");

loadHistoryBtn.addEventListener("click", function() {
    // 空手敲门，要数据
    fetch("http://127.0.0.1:8000/my_history")
    .then(function(response) {
        return response.json(); // 剥开包装
    })
    .then(function(data) {
        // 先把黑板擦干净
        historyBox.innerHTML = ""; 
        
        if (data.status === "success") {
            let records = data.history; 
            
            // 如果金库是空的
            if (records.length === 0) {
                historyBox.innerHTML = "<li style='text-align:center;'>你的日记本还是空的哦，快去拍张照吧！</li>";
                return;
            }
            
            // 循环发牌，贴条子
            for (let i = 0; i < records.length; i++) {
                let row = records[i]; 
                let time = row.time;  
                let words = row.ai_say; 
                
                // 注意这里用的是反引号 `，把变量动态嵌进去
                historyBox.innerHTML += `
                    <li style="margin-bottom: 15px; border-bottom: 1px dashed #ccc; padding-bottom: 5px;">
                        <span style="color: #888; font-size: 14px;">[${time}]</span> <br>
                        🤖 AI说：<b style="color: #ff1493;">${words}</b>
                    </li>
                `;
            }
        }
    })
    .catch(function(error) {
        historyBox.innerHTML = "<li style='color:red;'>哎呀，没联系上林哥的后端大本营！</li>";
    });
});