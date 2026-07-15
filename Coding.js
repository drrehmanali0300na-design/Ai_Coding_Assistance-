/*=========================================================
    CodePilot AI
    Coding.js
    Version 2.0
    Part 1
=========================================================*/

document.addEventListener("DOMContentLoaded", () => {

    console.log("🚀 CodePilot AI Started");

    initializeSidebar();
    initializeNotification();
    initializeCounters();
    initializeSearch();

});


/*=========================================================
                    Sidebar
=========================================================*/

function initializeSidebar(){

    const menuItems = document.querySelectorAll(".sidebar li");

    menuItems.forEach(item=>{

        item.addEventListener("click",()=>{

            menuItems.forEach(li=>{

                li.classList.remove("active");

            });

            item.classList.add("active");

        });

    });

}


/*=========================================================
                Notification
=========================================================*/

function initializeNotification(){

    const btn=document.querySelector(".notification-btn");

    if(!btn) return;

    btn.addEventListener("click",()=>{

        alert("🔔 No new notifications.");

    });

}


/*=========================================================
                Counter Animation
=========================================================*/

function initializeCounters(){

    const counters=document.querySelectorAll(".stat-card h3");

    counters.forEach(counter=>{

        let text=counter.innerText;

        if(text.includes("%")){

            animate(counter,99,"%");

        }

        else{

            animate(counter,parseInt(text),"");

        }

    });

}


function animate(element,target,symbol){

    let count=0;

    let speed=Math.max(10,Math.floor(target/2));

    const timer=setInterval(()=>{

        count++;

        element.innerText=count+symbol;

        if(count>=target){

            clearInterval(timer);

            element.innerText=target+symbol;

        }

    },speed);

}


/*=========================================================
                    Search
=========================================================*/

function initializeSearch(){

    const input=document.querySelector(".search-box input");

    const cards=document.querySelectorAll(".card");

    if(!input) return;

    input.addEventListener("keyup",()=>{

        const value=input.value.toLowerCase();

        cards.forEach(card=>{

            const text=card.innerText.toLowerCase();

            if(text.includes(value)){

                card.style.display="block";

            }

            else{

                card.style.display="none";

            }

        });

    });

}


/*=========================================================
                    Future
=========================================================*/

// Phase 2
// AI Chat

// Phase 3
// Code Generator

// Phase 4
// Debugger

// Phase 5
// Explain Code

// Phase 6
// File Upload

// Phase 7
// Python Flask Backend
/*=========================================================
                AI CHAT
=========================================================*/

function initializeChat(){

    const input = document.getElementById("userMessage");
    const button = document.getElementById("sendMessage");
    const chatBody = document.getElementById("chatBody");

    if(!input || !button || !chatBody){
        return;
    }

    button.addEventListener("click", sendMessage);

    input.addEventListener("keypress", function(e){

        if(e.key === "Enter"){

            sendMessage();

        }

    });

    function sendMessage(){

        const message = input.value.trim();

        if(message === "") return;

        const userMessage = document.createElement("div");

        userMessage.className = "user-message";

        userMessage.innerHTML = `

            <div class="chat-text">

                <h4>You</h4>

                <p>${message}</p>

            </div>

        `;

        chatBody.appendChild(userMessage);

        input.value = "";

        chatBody.scrollTop = chatBody.scrollHeight;

        showTyping();

    }

    function showTyping(){

        const typing = document.createElement("div");

        typing.className = "ai-message";

        typing.id = "typingBox";

        typing.innerHTML = `

            <div class="chat-icon">🤖</div>

            <div class="chat-text">

                <h4>CodePilot AI</h4>

                <p>Typing...</p>

            </div>

        `;

        chatBody.appendChild(typing);

        chatBody.scrollTop = chatBody.scrollHeight;

        setTimeout(()=>{

            typing.remove();

            aiReply();

        },1200);

    }

    function aiReply(){

        const ai = document.createElement("div");

        ai.className = "ai-message";

        ai.innerHTML = `

            <div class="chat-icon">🤖</div>

            <div class="chat-text">

                <h4>CodePilot AI</h4>

                <p>

                    Python backend will generate the
                    real AI response here.

                </p>

            </div>

        `;

        chatBody.appendChild(ai);

        chatBody.scrollTop = chatBody.scrollHeight;

    }

}

initializeChat();
/*=========================================================
                AI CODE GENERATOR
=========================================================*/

initializeCodeGenerator();

function initializeCodeGenerator(){

    const language = document.getElementById("language");
    const prompt = document.getElementById("prompt");
    const generateBtn = document.getElementById("generateBtn");
    const copyBtn = document.getElementById("copyBtn");
    const clearBtn = document.getElementById("clearBtn");
    const output = document.getElementById("generatedCode");

    if(
        !language ||
        !prompt ||
        !generateBtn ||
        !copyBtn ||
        !clearBtn ||
        !output
    ){
        return;
    }

    /*==============================
            Generate
    ==============================*/

    generateBtn.addEventListener("click",()=>{

        const lang = language.value;
        const text = prompt.value.trim();

        if(text===""){

            output.textContent="Please write a prompt first.";

            return;

        }

        output.textContent = generateDemoCode(lang,text);

    });


    /*==============================
            Copy
    ==============================*/

    copyBtn.addEventListener("click",()=>{

        navigator.clipboard.writeText(output.textContent);

        copyBtn.innerHTML="✅ Copied";

        setTimeout(()=>{

            copyBtn.innerHTML="📋 Copy";

        },1500);

    });


    /*==============================
            Clear
    ==============================*/

    clearBtn.addEventListener("click",()=>{

        prompt.value="";

        output.textContent="Your generated code will appear here...";

    });

}


/*=========================================================
            Demo Generator
=========================================================*/

function generateDemoCode(language,prompt){

    switch(language){

        case "html":

return `<!DOCTYPE html>
<html>

<head>

    <title>Demo</title>

</head>

<body>

    <h1>Hello World</h1>

</body>

</html>`;



        case "css":

return `body{

    margin:0;

    font-family:Arial;

    background:#0d1117;

    color:white;

}`;



        case "javascript":

return `function welcome(){

    console.log("Hello World");

}

welcome();`;



        case "python":

return `def welcome():

    print("Hello World")

welcome()`;


        case "react":

return `function App(){

    return(

        <h1>Hello React</h1>

    );

}

export default App;`;



        default:

return "// No Code";

    }

}
/*=========================================================
            CHAT HISTORY & LOCAL STORAGE
=========================================================*/

initializeChatHistory();

function initializeChatHistory(){

    const chatBody = document.getElementById("chatBody");

    if(!chatBody) return;

    loadChat();

}


/*=========================================================
                Save Chat
=========================================================*/

function saveChat(){

    const chatBody = document.getElementById("chatBody");

    if(!chatBody) return;

    localStorage.setItem(

        "codepilot-chat",

        chatBody.innerHTML

    );

}


/*=========================================================
                Load Chat
=========================================================*/

function loadChat(){

    const chatBody = document.getElementById("chatBody");

    const history = localStorage.getItem("codepilot-chat");

    if(history){

        chatBody.innerHTML = history;

        chatBody.scrollTop = chatBody.scrollHeight;

    }

}


/*=========================================================
                Clear Chat
=========================================================*/

function clearChat(){

    const chatBody = document.getElementById("chatBody");

    if(!chatBody) return;

    chatBody.innerHTML="";

    localStorage.removeItem("codepilot-chat");

}


/*=========================================================
                Time Stamp
=========================================================*/

function currentTime(){

    const now = new Date();

    let hour = now.getHours();

    let minute = now.getMinutes();

    if(minute<10){

        minute="0"+minute;

    }

    return hour + ":" + minute;

}


/*=========================================================
            Add Message
=========================================================*/

function addMessage(type,message){

    const chatBody=document.getElementById("chatBody");

    if(!chatBody) return;

    const div=document.createElement("div");

    div.className=type;

    if(type==="ai-message"){

        div.innerHTML=`

        <div class="chat-icon">

            🤖

        </div>

        <div class="chat-text">

            <h4>

                CodePilot AI

            </h4>

            <p>${message}</p>

            <small>${currentTime()}</small>

        </div>

        `;

    }

    else{

        div.innerHTML=`

        <div class="chat-text">

            <h4>

                You

            </h4>

            <p>${message}</p>

            <small>${currentTime()}</small>

        </div>

        `;

    }

    chatBody.appendChild(div);

    chatBody.scrollTop=chatBody.scrollHeight;

    saveChat();

}


/*=========================================================
            Future Ready
=========================================================*/

// Flask API

// AI Responses

// Voice Chat

// Image Upload

// File Upload

// Download Chat