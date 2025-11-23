<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>AI Chatbot</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      max-width: 700px;
      margin: 2rem auto;
    }
    #chat {
      border: 1px solid #ddd;
      border-radius: 6px;
      padding: 1rem;
      height: 400px;
      overflow-y: auto;
      margin-bottom: 1rem;
      background: #fdfdfd;
    }
    .user {
      color: #1a73e8;
      margin: 0.3rem 0;
    }
    .bot {
      color: #188038;
      margin: 0.3rem 0;
    }
    #input {
      width: 80%;
      padding: 0.5rem;
    }
    #send {
      padding: 0.5rem 1rem;
      margin-left: 0.5rem;
    }
  </style>
</head>
<body>
  <h2>AI Chatbot</h2>
  <div id="chat"></div>
  <input id="input" placeholder="Type a message..." />
  <button id="send">Send</button>

  <script>
    const chatDiv = document.getElementById('chat');
    const input = document.getElementById('input');
    const sendBtn = document.getElementById('send');

    // Keep conversation history on the frontend
    let history = [];

    function appendMessage(role, text) {
      const p = document.createElement('p');
      p.className = role === 'user' ? 'user' : 'bot';
      p.textContent = (role === 'user' ? 'You: ' : 'Bot: ') + text;
      chatDiv.appendChild(p);
      chatDiv.scrollTop = chatDiv.scrollHeight;
    }

    async function sendMessage() {
      const text = input.value.trim();
      if (!text) return;

      appendMessage('user', text);
      input.value = '';

      // show typing indicator
      const typing = document.createElement('p');
      typing.className = 'bot';
      typing.textContent = 'Bot: ...thinking...';
      chatDiv.appendChild(typing);
      chatDiv.scrollTop = chatDiv.scrollHeight;

      const payload = {
        user: "anonymous",
        message: text,
        history: history
      };

      try {
        const res = await fetch('http://127.0.0.1:8000/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await res.json();

        chatDiv.removeChild(typing);
        appendMessage('bot', data.reply);

        history.push({ role: "user", content: text });
        history.push({ role: "assistant", content: data.reply });

      } catch (err) {
        chatDiv.removeChild(typing);
        appendMessage('bot', 'Error: ' + err.message);
      }
    }

    sendBtn.onclick = sendMessage;
    input.addEventListener('keypress', (e) => {
      if (e.key === 'Enter') sendMessage();
    });
  </script>
</body>
</html>
