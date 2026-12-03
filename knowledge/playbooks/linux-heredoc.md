title: Write multi-line files from scripts
keywords: heredoc, çok satırlı dosya, cat eof
1. Use cat > file << 'EOF' ... EOF; quoting EOF stops variable expansion.
Pitfalls: unexpected expansion.
