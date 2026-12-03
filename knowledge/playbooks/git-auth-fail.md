title: git push asks for a password or fails
keywords: git push hatası, authentication failed, github şifre, token git
1. GitHub no longer accepts account passwords; the user needs a token or SSH key.
2. Set up gh auth login (the user logs in) or an SSH key added to their account.
3. Check the remote URL with git remote -v.
Pitfalls: pasting tokens into commands that end up in history.
