const input=document.getElementById("user-input");

input.addEventListener("keypress",function(e){
    if(e.key==="Enter"){
        sendMessage();
    }
});

function getTime(){
    return new Date().toLocaleTimeString([],{
        hour:'2-digit',
        minute:'2-digit'
    });
}

async function sendMessage(){

    const text=input.value.trim();

    if(text==="") return;

    const chat=document.getElementById("chat-box");

    chat.innerHTML+=`
    <div class="user-message">
        ${text}
        <div class="time">${getTime()}</div>
    </div>
    `;

    chat.scrollTop=chat.scrollHeight;

    input.value="";

    const response=await fetch("/chat",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            message:text
        })

    });

    const data=await response.json();

    chat.innerHTML+=`
    <div class="bot-message">
        ${data.response.replace(/\n/g,"<br>")}
        <div class="time">${getTime()}</div>
    </div>
    `;

    chat.scrollTop=chat.scrollHeight;
}