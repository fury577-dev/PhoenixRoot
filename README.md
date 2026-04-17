# 🔴 PhoenixRoot Lite – Mark X  
### Offensive Security Framework (Lite Edition | CLI-Based)

> *“Less power. Same discipline.”*

**PhoenixRoot Lite** is the **restricted edition of PhoenixRoot**, designed to provide core red teaming functionality while keeping advanced modules **locked**.

It uses the same architecture, same CLI style, and same mindset — but with **limited access**.

### NOTE:-
PhoenixRoot is a Python-based, CLI-driven offensive security framework that brings essential red teaming tools into one unified terminal environment. Built for penetration testers, red teamers, CTF players, and cybersecurity learners, it focuses on real-world workflows without relying on a GUI.

Often, while working on a task or using a specific tool, users face limitations because they are restricted to a **lite version that doesn’t unlock the tool’s full potential.** PhoenixRoot aims to bridge that gap by providing a more complete and practical toolkit, allowing users to perform tasks more efficiently without being held back by feature restrictions.

---

## 🚨 What is PhoenixRoot Lite?

PhoenixRoot Lite is a **lightweight, access-controlled version** of the PhoenixRoot framework.

It is intended for:
- Learning and practice  
- CTF environments  
- Safe lab usage  
- Users who only need core modules  

All non-essential and advanced payloads are **disabled**.

---

## ⚙️ Core Capabilities

- CLI-based offensive framework  
- Python-powered  
- Minimal and fast  
- Same structure as PhoenixRoot (Full)  
- Access-controlled module system  

---

## 🧰 Module Access Map (Mark X)

Below is the **module access list** for **PhoenixRoot Lite – Mark X**.

### 🔓 Accessible Modules

- `phoenixrootbreaker` – **Access Granted**  
- `phoenixrootdir` – **Access Granted**  
- `phoenixrootexploit` – **Access Granted**  
- `phoenixrootfuzz` – **Access Granted**  
- `phoenixrootlistener` – **Access Granted**  
- `phoenixrootps` – **Access Granted**  
- `phoenixrootrecon` – **Access Granted**  
- `phoenixrootsniffer` – **Access Granted**  
- `phoenixrootsqli` – **Access Granted**  
- `phoenixrootvenom` – **Access Granted (Payloads Enabled)**  

---

### 🔒 Locked Modules

All remaining PhoenixRoot modules are **locked** in the Lite edition.

This includes:
- Privilege escalation modules  
- Wireless attack modules  
- Active Directory attack chains  
- Backdoor creation  
- Phishing toolkit  
- RedJarvis AI assistant  
- Advanced payload chains  

> Locked modules are visible in the framework but **cannot be executed**.

---

## 🎯 Payload Access (Lite)

- Standard payloads are **enabled**  
- All predefined payloads can be used  
- Advanced payload chaining is **locked**  
- Persistence and stealth payloads are **locked**  

---

## 🤖 AI Update — RedJarvis (Mark 50)

Mark XLVII introduces **RedJarvis**, an integrated AI assistant that brings code-aware, interactive intelligence to PhoenixRoot. This isn't just a scripted helper — it's an AI-powered assistant that understands natural language, reads codebase, and helps plan and run safe operations.

### What RedJarvis does

- **Repository Q&A (RAG):** indexes the codebase with embeddings + FAISS so can ask natural language questions about code and receive answers that cite file paths.
- **Streaming Chat:** interactive, token-by-token responses in a Jarvis-like style (`RedJarvis: Sir, ...`) using local LLMs.
- **Hybrid LLM Backends:** Ollama-first (local LLaMA models) with a Hugging Face transformers fallback.
- **NL → Command:** converts plain English into concrete PhoenixRoot commands (e.g., "scan 10.0.0.0/24 for ssh stealth" → `python -m phoenixrootps --target 10.0.0.0/24 --service ssh --stealth`).
- **Safe Execution:** runs only whitelisted commands, with two execution backends (local or Docker sandbox), timeouts, and daily audit logs.
- **Introspection:** inspects modules and CLI entrypoints, extracts argparse patterns, lists functions and classes.
- **Voice-ready:** architecture supports adding voice input/output so pcan later interact by speech.
- **Developer-focused:** built as a code-aware assistant — helpful for debugging, planning attacks in lab environments, and documenting modules.

## 🧰 Total Red Team Packages (Mark 50)

Below is the **complete PhoenixRoot toolset**, mapped directly from the project directory.


### 🔍 Reconnaissance & Enumeration

* `phoenixrootrecon` – Web & target reconnaissance
* `phoenixrootfinger` – Service and user fingerprinting
* `phoenixrootwp` – WordPress reconnaissance
* `phoenixrootfuzz` – Parameter & endpoint fuzzing
* `phoenixrootdir` – Directory brute forcing
* `phoenixrootps` – Advanced port scanning
* `phoenixrootphoneosint` – Phone Number Information Gathering Like Home Address, ID Cards, Connected No. and more.

---

### 🌐 Web Exploitation

* `phoenixrootsqli` – SQL Injection exploitation
* `phoenixrootxss` – Cross-Site Scripting scanner
* `phoenixrootlfi` – Local File Inclusion attacks
* `phoenixrootexploit` – Exploit assistance framework

---

### 🧠 Active Directory & Network Attacks

* `phoenixrootldap` – LDAP enumeration & AD discovery
* `phoenixrootasreproast` – AS-REP Roasting
* `phoenixrootpoison` – LLMNR / NBT-NS poisoning (Responder-like)
* `phoenixrootbreaker` – Authentication & protocol abuse

---

### 📡 Wireless & Proximity Attacks

* `phoenixrootevil` – Evil Twin rogue access point
* `phoenixrootdeauth` – Wi-Fi deauthentication attack
* `phoenixrootmitm` – Man-in-the-Middle attacks
* `phoenixrootbluejack` – Bluetooth Bluejacking
* `phoenixrootbluesnarf` – Bluetooth Bluesnarfing

---

### 🔓 Payload, Traffic & Disruption

* `phoenixrootvenom` – Payload generation framework
* `phoenixrootsniffer` – Packet sniffing and capture
* `phoenixrootdos` – Denial of Service testing

---

### 🧪 Post-Exploitation & Persistence

* `phoenixrootpriv-esc` – Privilege escalation (Mark XLV upgrade)
* `phoenixrootlistener` – Reverse shell listener
* `PhoenixRoot-Backdoor` – Windows/Linux backdoor creator
* `phoenixroottunnel` – TCP / UDP tunneling & pivoting
* `phoenixroothost` – Private HTTP SERVER TO PUBLIC
* `phoenixrootdrive` – Data transfer & exfiltration utility
* `phoenixrootlog` – Evidence and artifact collection
* `phoenixrootsteg` – Steganography for payload & data hiding

---

### 🎭 Social Engineering

* `PhoenixRoot-Phisher` – Phishing framework & launcher

---


## 🖥️ Installation

```bash
git clone https://github.com/fury577/PhoenixRoot.git
cd PhoenixRoot
python3 installer.py
```

## 🧠 Why PhoenixRoot Lite?

PhoenixRoot Lite exists to:

- Teach fundamentals  
- Encourage discipline  
- Reduce misuse  
- Provide a safe entry point  

Same mindset.  
Limited reach.

---

## ⚠️ Disclaimer

PhoenixRoot Lite is intended **only for educational and authorized testing purposes**.  
Misuse is strictly prohibited.

---

## 📜 License

MIT License
See the `LICENSE` file for details.

## 🔴 Final Note

PhoenixRoot Lite shows you the tools.  
PhoenixRoot Full shows you the war.

### 🧠 Final Thoughts 

PhoenixRoot isn't just a toolkit — it's a part of me.

You can try to separate me from the framework,  
strip it down to scripts and modules,  
but at the end of the day...

> **I am PhoenixRoot.**

I built it in the command line.  
I debugged it in the dead of night.  
Every scan, every payload, every exploit — it has my fingerprint on it.

So no, it's not just a suit of tools.  
**The tools and I — we’re one.**

🛠️ Built with grit. Run with purpose.  
💻 Hack like you mean it.

### Latest Videos of this Tool 
> **https://instagram.com/redr00t_cyber**

### Note
Use this Tool for Educational purpose i am not responsible if you doing any against laws activities

## Want full version of PhoenixRoot?
Well you can forget it, I am PhoenixRoot, the tool and I are one, to turn over the tool would be to turn over myself …. And if I do this, then I am your servent or your weapon, so, what you’re looking for sir you cannot get it.

## 🔮 What's Next?

Mark XLVII is here... but this isn't the end.

> One day, there will be a final release — **Mark 85**.

And when **Mark 85** arrives,  
it won’t just be an update...  
it’ll be a **declaration** — the **King of Cybersecurity**.

But don't get me wrong...  
I'm not saying that the god of technology has taken human form for the first time.

I'm just saying... **PhoenixRoot Mark 85** will be close.

**IF YOU ARE NOTHING WITHOUT THE REDROOT THEN YOU SHOULDN'T HAVE IT**

> 👑 **Prepare for the legend.**
<p align="center">
  <img src="PhoenixRoot.webp" alt="PhoenixRoot Screenshot" width="600"/>
</p>
