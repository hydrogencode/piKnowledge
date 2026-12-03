title: Call the Gemini API from a script
keywords: gemini api, google ai, yapay zeka api, ai script, llm api, prompt
1. Use the google-genai Python package in a venv; the key comes from an environment variable or a private file.
2. Handle 429 (quota) and 503 (busy) by waiting and retrying a few times.
3. Keep requests small; free tiers have daily limits.
4. Never print or share the key.
Pitfalls: keys in code; no retry on busy errors.
