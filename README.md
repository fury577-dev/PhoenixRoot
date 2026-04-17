# 🦅 PhoenixRoot Framework

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![User: fury577](https://img.shields.io/badge/Developer-fury577-red.svg)](https://github.com/fury577-dev)

**PhoenixRoot** is a comprehensive, modular offensive security framework built entirely in Python. It consolidates essential red-teaming tools—ranging from deep reconnaissance to advanced post-exploitation—into a unified, high-performance CLI environment.

Designed for efficiency and stealth, PhoenixRoot allows security professionals to conduct systematic audits without the overhead of heavy GUI-based suites.

---

## 🛠️ Core Architecture

PhoenixRoot is built on a **Modular Entrypoint System**. Every tool within the suite operates as an independent Python module, allowing for:
- **Zero-Dependency Conflicts:** Modules only load what they need.
- **Rapid Extension:** Easily add custom scripts to the `phoenixroot` namespace.
- **Cross-Platform Compatibility:** Runs natively on any Unix-like system with Python 3.10+.

---

## 🚀 Integrated Toolsets

### 🔍 Intelligence & Reconnaissance
*   **`phoenixrootrecon`**: Deep target profiling and web footprinting.
*   **`phoenixrootfinger`**: Multi-layered stack identification (CMS, WAF, Frameworks).
*   **`phoenixrootwp`**: Targeted WordPress auditing (Version, Users, Plugins, Themes).
*   **`phoenixrootphoneosint`**: Global mobile intelligence and OSINT data gathering.
*   **`phoenixrootps`**: Advanced port discovery with service banner grabbing.

### 🌐 Web Application Auditing
*   **`phoenixrootxss`**: Automated scanner for reflected Cross-Site Scripting.
*   **`phoenixrootsqli`**: Injection engine for detecting and testing SQL vulnerabilities.
*   **`phoenixrootlfi`**: Local File Inclusion (LFI) path traversal tester.
*   **`phoenixrootfuzz`**: High-speed parameter and endpoint discovery (Fuzzer).
*   **`phoenixrootdir`**: Recursive directory and hidden asset brute-forcing.

### 🧠 Network & Infrastructure
*   **`phoenixrootldap`**: Active Directory and LDAP object enumeration.
*   **`phoenixrootpoison`**: LLMNR/NBT-NS/mDNS traffic poisoning and sniffing.
*   **`phoenixrootdos`**: Network stress testing suite (SYN/ICMP/UDP flood variants).
*   **`phoenixrootmitm`**: Man-in-the-Middle framework with ARP spoofing.
*   **`phoenixrootdeauth`**: Targeted Wi-Fi deauthentication and disruption.

### 🧪 Post-Exploitation & Exfiltration
*   **`phoenixrootsteg`**: LSB-based steganography for covert data embedding in images.
*   **`phoenixroottunnel`**: TCP tunneling and remote port forwarding utility.
*   **`phoenixrootdrive`**: Encrypted data exfiltration via standard protocols.
*   **`phoenixrootlog`**: Automated system artifact and evidence collection.
*   **`phoenixroothost`**: Instant HTTP service for field file-sharing.

---

## 🖥️ Installation

### 1. Requirements
Ensure you have Python 3.10+ and `pip` installed.

### 2. Setup
```bash
# Clone the repository
git clone https://github.com/fury577-dev/PhoenixRoot.git
cd PhoenixRoot

# Run the automated environment setup
python3 installer.py
```

---

## 📖 Operational Usage

Execute any module directly from the root directory using the `-m` flag.

**General Syntax:**
```bash
python3 -m <module_name> [arguments]
```

**Quick Starts:**
*   **Scan for XSS:** `python3 -m phoenixrootxss -u "http://target.com/page?id=1"`
*   **Trace Phone Info:** `python3 -m phoenixrootphoneosint -n +1234567890`
*   **Network Stress Test:** `sudo python3 -m phoenixrootdos -t 192.168.1.50 -m syn`
*   **WordPress Audit:** `python3 -m phoenixrootwp -u "https://blog.target.com"`

---

## ⚠️ Legal Disclaimer

PhoenixRoot is provided for **authorized security auditing and educational purposes only**. Using this tool against targets without prior written consent is illegal. The developer (**fury577**) assumes no liability for damages caused by misuse.

---

<p align="center">
  <b>Developed by fury577</b><br>
  Built for the next generation of security researchers.
</p>
