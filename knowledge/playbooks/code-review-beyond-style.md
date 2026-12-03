title: Look past style in a code review for real logic issues
keywords: code review mantik hatasi, stil disinda inceleme, gercek bug yakalama
1. Check style and formatting quickly, ideally with automated tooling instead of manual review time.
2. Spend the actual review time tracing through the logic for correctness.
3. Ask what happens with edge cases and unexpected inputs, not just the happy path.
4. Leave comments that explain why a change is a concern, not just that it is one.
Pitfalls: a review that focuses entirely on formatting and naming can approve code with a genuine logic bug that style checks would never catch.
