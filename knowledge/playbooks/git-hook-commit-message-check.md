title: Enforce commit message format with a git hook
keywords: git hook commit mesaji kontrolu, format zorunlulugu, commit-msg hook
1. Create a commit-msg hook script in the repository's hooks folder.
2. Write logic in the script that checks the commit message against your required format.
3. Make the hook executable so git actually runs it before accepting a commit.
4. Reject the commit from within the script if the message doesn't match the expected format.
Pitfalls: git hooks stored in the local .git folder aren't shared automatically through cloning, so a team needs a separate setup step to apply the same hook everywhere.
