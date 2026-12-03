title: Keep a consistent export convention in JavaScript modules
keywords: javascript module export tutarliligi, default named export, import kolaylastirma
1. Decide on a project-wide convention for when to use a default export versus named exports.
2. Apply that convention consistently across modules rather than mixing styles file by file.
3. Document the convention briefly if the project has multiple contributors.
4. Refactor an inconsistent older module to match the convention when you're already editing it.
Pitfalls: mixing default and named exports inconsistently across a codebase makes it harder to predict how to import from any given file without checking it first.
