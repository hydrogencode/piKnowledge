title: Settings files for a program
keywords: config, ayar dosyası, settings, json config, yaml, toml, env file
1. Keep settings in a JSON, TOML (tomllib) or env file next to the program; secrets in a separate private file.
2. Provide defaults in code so a missing key does not crash.
3. Validate types and ranges when loading.
4. Write settings atomically (temporary file then rename).
Pitfalls: secrets committed with the code; crashing on a missing optional key.
