# 🤖 AI Assistant: Professional Local LLM Interface

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black?style=for-the-badge)

A premium, high-performance desktop web interface designed for locally installed Large Language Models. This project bridges the gap between local privacy and a high-end User Experience (UX).

<img width="1906" height="953" alt="Screenshot 2026-02-16 183414" src="https://github.com/user-attachments/assets/53593cd7-2ae8-42de-bb3b-26e9db53521b" />


---

## Why This Project?

Most AI interfaces feel "small" on large desktop monitors. This project is specifically engineered for **Desktop Power Users**, featuring:
* **Mega-Visibility UI:** 30px bold typography for effortless reading.
* **Privacy-Centric:** 100% offline. Your data never touches the cloud.
* **Hardware Optimized:** Specifically tuned to run smoothly on systems with limited RAM (using `tinydolphin`).

---

##  Key Features

- 🖥️ **Desktop-First Design:** Custom CSS to prevent the "stretched" look on wide monitors.
- ⚡ **Real-time Streaming:** Experience lightning-fast, word-by-word response streaming.
- 🎨 **ChatGPT-Style UX:** Clean, dark-themed aesthetics with professional chat bubbles.
- 🛠️ **Memory Efficient:** Uses lightweight architecture to ensure your PC stays fast.

---

## Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit (Python-based Web Framework) |
| **Backend** | Ollama (Local LLM Engine) |
| **Model** | TinyDolphin (Default) / Any Ollama Model |
| **Styling** | Custom CSS Injection |

---

## Installation & Setup

### 1. Prerequisites
Install **Ollama** from [ollama.com](https://ollama.com).

### 2. Prepare the Model
Open your terminal/CMD and pull the lightweight model:

```bash
ollama pull tinydolphin
```
3. Clone & Install Dependencies

```Bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
pip install streamlit requests
```
4. Run the App
```Bash
streamlit run app.py
```
 Deployment Note
Important: This application is designed to run LOCALLY.
Since it connects to your local hardware (Ollama) via localhost, deploying it to the cloud (like Streamlit Community Cloud) will not work unless you configure a remote API tunnel. For the best experience, run it on your own machine.

 Contributing
Contributions are welcome! If you have ideas for better UI components or performance tweaks, feel free to fork the repo and submit a pull request.

Developed with BY INSHARAH SYED





