title: A chat web page for an AI model
keywords: chatbot sayfası, ai sohbet, chat ui, web chat, yapay zeka arayüzü
1. Small Flask or FastAPI backend that calls the model; the key stays on the server.
2. Simple HTML page with a message list and input box; stream answers if possible.
3. Limit message size and add basic authentication if reachable from the network.
Pitfalls: exposing the API key in the page.
