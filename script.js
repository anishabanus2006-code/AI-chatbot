async function sendMessage(){

    let input = document.getElementById("message");

    let message = input.value;

    if(message.trim() === ""){
        return;
    }

    let chatBox = document.getElementById("chat-box");

    // USER MESSAGE
    chatBox.innerHTML += `
        <div class="user-message">
            <div class="message">
                ${message}
            </div>
        </div>
    `;

    input.value = "";

    // TYPING
    chatBox.innerHTML += `
        <div class="bot-message" id="typing">
            <div class="message">
                Typing...
            </div>
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

    // API CALL
    let response = await fetch("/chat",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            message:message
        })
    });

    let data = await response.json();

    document.getElementById("typing").remove();

    // BOT MESSAGE
    chatBox.innerHTML += `
        <div class="bot-message">
            <div class="message">
                ${data.reply}
            </div>
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;
}