# Security

**Report a weakness in this tool:** open an issue in this repository. Say what you did and what happened. Never put a real key, password or personal detail in it. If the report would put people at risk, only ask for a private way to send it.

**How it is built**

- No network access, no accounts and nothing to install. It uses only Python's own library.
- It reads files and never changes or runs them.
- It never prints the secret itself, so its output is safer to share. It still shows file names.
- Limits on file and archive size stop a hostile file from filling your memory.

**Use it only on files that you own or have permission to check.**
