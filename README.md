# LocalMan 🐧
**Muscle Memory for your Terminal.**

LocalMan is a Python CLI tool that acts as a Linux Command Tutor. It uses a local AI (Phi-3) to convert your natural language questions into commands and forces you to type them out to build muscle memory.

## Prerequisites (Must Read)
Before running the code, you need to set up your environment.

1. **Linux**: Designed for Pop!_OS, Ubuntu, or Debian.
2. **Ollama**: You must have [Ollama](https://ollama.com) running in the background.
   ```bash
   curl -fsSL [https://ollama.com/install.sh](https://ollama.com/install.sh) | sh
   ollama pull phi3
