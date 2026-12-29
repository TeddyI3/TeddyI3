**English** · [Italiano](README.it.md) · Project to open first: [Magi](https://github.com/TeddyI3/magi-system)

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.svg">
  <img src="assets/cover-light.svg" width="740" alt="Terminal running nmap -sV d4m0cl3. Open ports: 443 web app pentest, 445 internal network pentest, 1080 socks pivoting, 1883 mqtt / iot, 5432 nis2 registry. Federico Tedeschi, Penetration Tester · Cybersecurity Engineer. I wrote software before testing it.">
</picture>
</p>

## Executive summary: who I am

I'm **Federico Tedeschi** (`d4m0cl3`), **Penetration Tester and Cybersecurity Engineer** in Rome, Italy: I test web applications and internal and external networks at Secure Network (BV Tech Group). I came to offensive security from software development: more than three years of web applications in C# and ASP.NET, data collection over MQTT and static code analysis. When I test an application I know how it was built, where it tends to break and which fix is realistic for the people who maintain it, so I put as much care into the report as into the test.

**[Magi, a shell where AI models vote on risky commands](https://github.com/TeddyI3/magi-system)** · [LinkedIn](https://www.linkedin.com/in/federico-tedeschi/)

## Attack path: my career

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/attack-path-dark.svg">
  <img src="assets/attack-path-light.svg" width="740" alt="Three connected steps. 2022, Sistemi&amp;Soluzioni: I write code. 2024, BV Tech: I start analyzing it. 2026, Secure Network: I attack applications and networks.">
</picture>
</p>

Open a role for the details, most recent first.

<details>
<summary><strong>Penetration Tester</strong>, Secure Network S.r.l. (BV Tech Group) · January 2026 – present</summary>

Authorized security tests for public administration and banking clients, from reconnaissance to report delivery.

- Web application penetration testing (WAPT) following the OWASP methodology
- External and internal network penetration testing (ENPT/INPT), with pivoting through SSH tunnels and SOCKS proxies
- Vulnerability assessment and red team-oriented activities
- Technical and executive reports, with evidence and remediation
- Internal tooling for reporting and delivery, including a Markdown-to-DOCX report generator
- Teaching on an Information Security Awareness course: 3 sessions of 6 hours, with a dedicated track for management

</details>

<details>
<summary><strong>Software Development Analyst</strong>, BV Tech S.p.A. · October 2024 – December 2025</summary>

Defense, Space and State Security business unit.

- Applications collecting data from heterogeneous systems for cybersecurity, over MQTT and IoT devices
- Static code analysis with SonarQube
- Research in modeling & simulation
- Administration of Linux servers and of services containerized with Docker

</details>

<details>
<summary><strong>Full-Stack Developer</strong>, Sistemi&amp;Soluzioni S.r.l. · March 2022 – October 2024</summary>

- Web applications in C#, ASP.NET (MVC and Core) and Python
- MVC, MVVM and microservice architectures
- Design, implementation and optimization of relational databases
- Secure coding: preventing XSS, CSRF and SQL injection
- Technical support and maintenance

</details>

## Findings: my projects

I still write code: internal tooling at work, my own projects here on GitHub.

### F-01 · Magi

A terminal shell with a council of three AI models, reached through the CLIs already installed (Claude Code, Codex, Antigravity, Ollama), so no API keys are needed. It puts risky commands to a vote before running them: destructive ones need two votes out of three, irreversible ones all three. It can hand development, testing and security audits to agents that work on a copy of the project; the user always decides what to apply.

**Stack:** Rust · 2026<br>
**Evidence:** [TeddyI3/magi-system](https://github.com/TeddyI3/magi-system)

### F-02 · NIS2 Registry

A relational database that records the assets, services, dependencies and responsibilities of entities under NIS2, the EU cybersecurity directive. It exports to CSV the categorized list of activities and services required by Art. 30 of Italian Legislative Decree 138/2024. Trigger-based audit log, automated tests and technical documentation. It is my university project work; the data is simulated.

**Stack:** PostgreSQL · 2026<br>
**Evidence:** [TeddyI3/pw19-nis2-registry](https://github.com/TeddyI3/pw19-nis2-registry)

### F-03 · Self-hosted homelab

A VPS I administer myself: Git server, HTTPS reverse proxy and single sign-on in front of the services. It runs the web apps I write for my own use: one for expenses and income, one that tracks my car's data and faults, and a web desktop to manage the server.

**Stack:** Linux · Docker Compose · Caddy · Authelia · Forgejo

### F-04 · Spartans of the Galaxy

Team project for the NASA Space Apps Challenge 2021, "Virtual Planetary Exploration v2.0" challenge: a web page with interactive 3D models of machines that find, mine and haul resources on the Moon.

**Stack:** JavaScript · three.js · 2021<br>
**Evidence:** [TeddyI3/SpartansOfTheGalaxy](https://github.com/TeddyI3/SpartansOfTheGalaxy)

### F-05 · Spectra

A desktop application that analyzes and compares the spectra of WAV audio files.

**Stack:** Python · PyQt5 · SciPy · 2020–2021<br>
**Evidence:** [TeddyI3/WAVECOMPARER---SPECTRA](https://github.com/TeddyI3/WAVECOMPARER---SPECTRA)

## Toolkit: my skills

| Area | Skills and tools |
|---|---|
| **Offensive security** | WAPT, ENPT/INPT, vulnerability assessment, red teaming, SSH/SOCKS pivoting, macOS malware analysis |
| **Tools** | Burp Suite Pro, Nmap and NSE, Recon-ng, OpenVAS, SQLMap, Metasploit, GoPhish |
| **Code security** | SAST with SonarQube, SCA with Snyk, secure coding, hardening |
| **Development** | C#, ASP.NET MVC and Core, Python, SQL, C/C++, Swift (basics), REST APIs, Git, GitFlow, GitLab CI/CD |
| **Systems** | Linux, Windows, macOS, Bash, Zsh, PowerShell, Docker, VirtualBox, VMware |
| **Services and protocols** | Caddy, Authelia, Forgejo, MQTT |
| **LLMs** | Orchestration of multiple models, local models with Ollama and llama.cpp |

## Appendix: education, languages, outside work

**Education**

- **Bachelor's degree in Computer Science for Digital Businesses (L-31)**, Università Telematica Pegaso: since February 2025, thesis expected in February 2027
- **Computer Science and Digital Communication**, University of Bari Aldo Moro: 2020–2024, not completed
- **High school diploma, applied sciences**, IIS Maria Pia, Taranto: 2013–2018

**Languages:** Italian (native), English C1 (EF SET).

**Outside work:** CTFs and virtualized labs, experiments such as Linux on an iPhone 8, competitive baseball up to Serie B in the Italian league.
