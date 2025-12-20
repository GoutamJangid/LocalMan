# LocalMan 🐧  
**Muscle Memory for your Terminal.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)  
![Platform](https://img.shields.io/badge/Platform-Pop!_OS%20%7C%20Ubuntu-orange)  
![AI](https://img.shields.io/badge/AI-Ollama-purple)

---

## 🚀 What is LocalMan?

**LocalMan** is a privacy-first CLI tool for Linux.  
It uses a **local AI model (Phi-3 via Ollama)** to translate your natural-language questions into terminal commands — but **forces you to type the command yourself**.

**Stop copy-pasting. Start learning.**

LocalMan is designed to build **real terminal muscle memory**, not dependency on AI copilots.

---

## 🛠️ Prerequisites

Before running LocalMan, you must have **Ollama** installed and the required model pulled.

```bash
# 1. Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Pull the Phi-3 model (lightweight & fast)
ollama pull phi3
