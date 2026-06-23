const chatBox = document.getElementById("chatBox");

async function sendMessage(){

    const input = document.getElementById("userInput");

    const message = input.value.trim();

    if(message === "") return;

    addMessage(message, "user");

    input.value = "";

    const typing = document.createElement("div");

    typing.classList.add("bot-message");

    typing.innerHTML = "Typing...";

    chatBox.appendChild(typing);

    chatBox.scrollTop = chatBox.scrollHeight;

    const response = await fetch("/chat", {

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            message:message
        })

    });

    const data = await response.json();

    typing.remove();

    addMessage(data.reply, "bot");
}

function addMessage(message, sender){

    const div = document.createElement("div");

    div.classList.add(
        sender === "user"
        ? "user-message"
        : "bot-message"
    );

    div.innerHTML = message;

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;
}

document
.getElementById("userInput")
.addEventListener("keypress", function(e){

    if(e.key === "Enter"){
        sendMessage();
    }

});