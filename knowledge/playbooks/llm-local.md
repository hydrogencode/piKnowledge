title: Run a small language model on the Pi
keywords: yerel yapay zeka, local llm, llama.cpp, ollama, offline ai, chatbot offline, dil modeli
1. Use llama.cpp (build with cmake) or Ollama's ARM64 build.
2. Choose small quantized models (1 to 3 billion parameters, Q4) for a 4 to 8 GB Pi.
3. Expect a few words per second; keep prompts short.
4. Check memory with free -h before loading bigger models.
Pitfalls: models larger than RAM; overheating during long runs.
