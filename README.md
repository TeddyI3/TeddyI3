<p>
<img src="assets/cover.svg" width="100%" alt="TeddyI3, Federico Tedeschi: Penetration Tester and Cybersecurity Engineer. Three linked hexagons, in the style of Magi, answer the command whoami: developer 2022–2024, analyst 2024–2025, pentester since 2026.">
</p>

**English** · [Italiano](README.it.md) · [LinkedIn](https://www.linkedin.com/in/federico-tedeschi/)

## 概要 Executive summary

**I wrote software before testing it.** I'm Federico Tedeschi (`TeddyI3`), penetration tester and cybersecurity engineer at Secure Network (BV Tech Group) in Rome: I test web applications and networks, both internal and external. Before that I spent more than three years in development: web applications in C# and ASP.NET, data collection over MQTT, static code analysis.

When I test an application I know how it was built, where it tends to break and which fix is realistic for the people who maintain it. I put as much care into the report as into the test.

## 所見 Findings: what I build

### F-01 · [Magi](https://github.com/TeddyI3/magi-system)

A terminal shell where a council of three AI models votes on risky commands before they run.

<p>
<a href="https://github.com/TeddyI3/magi-system"><img src="assets/magi-vote.svg" width="640" alt="A vote in Magi on git push --force origin main, an irreversible command. Melchior approves. Balthasar denies: it can erase other people's remote commits. Casper sets a condition: the same result is possible in a recoverable way. Blocked, one vote out of three; the user decides. Safer version: git push --force-with-lease origin main."></a>
</p>

Destructive commands need two votes out of three, irreversible ones all three, and the last word is always yours. Magi works through the CLIs you already have (Claude Code, Codex, Antigravity, Ollama), so it needs no API keys. It can also hand development, testing and security audits to agents that work on a copy of the project: you decide what goes in.

Written in Rust. The [security analysis](https://github.com/TeddyI3/magi-system/blob/main/docs/SECURITY.md) covers the threat model and the problems found and fixed.

| ID | Other findings |
|---|---|
| **F‑02** | **[NIS2 registry](https://github.com/TeddyI3/pw19-nis2-registry)** · PostgreSQL · 2026<br>Assets, services, dependencies and responsibilities of entities under NIS2, the EU cybersecurity directive, with a trigger-based audit log and automated tests. Exports to CSV the categorized list of activities and services required by Art. 30 of Italian Legislative Decree 138/2024. University project, simulated data. |
| **F‑03** | **Self-hosted homelab** · Docker Compose, Caddy, Authelia, Forgejo<br>A VPS I administer myself: Git server, HTTPS reverse proxy and single sign-on in front of the web apps I write for my own use (expenses, my car's data and faults, a web desktop for the server). |
| **F‑04** | **[Spartans of the Galaxy](https://github.com/TeddyI3/SpartansOfTheGalaxy)** · JavaScript, three.js · 2021<br>Interactive 3D models of machines that find, mine and haul resources on the Moon. Team project for the NASA Space Apps Challenge. |
| **F‑05** | **[Spectra](https://github.com/TeddyI3/WAVECOMPARER---SPECTRA)** · Python, PyQt5, SciPy · 2020–2021<br>Desktop app that analyzes and compares the spectra of WAV audio files. |

## 経路 Attack path: how I got here

1. `TA0001` Initial access · March 2022 – October 2024<br>
   **Full-Stack Developer**, Sistemi&Soluzioni S.r.l. Web applications in C#, ASP.NET (MVC and Core) and Python, relational databases, secure coding against XSS, CSRF and SQL injection.
2. `TA0009` Collection · October 2024 – December 2025<br>
   **Software Development Analyst**, BV Tech S.p.A., Defense, Space and State Security business unit. Software that collects data from heterogeneous systems over MQTT and IoT devices, static analysis with SonarQube, research in modeling and simulation, Linux servers and Docker.
3. `TA0008` Lateral movement · January 2026 – present<br>
   **Penetration Tester**, Secure Network S.r.l. (BV Tech Group). Authorized tests for public administration and banking clients, from reconnaissance to report: web applications with the OWASP methodology, external and internal networks with pivoting through SSH and SOCKS, vulnerability assessment, red team-oriented activities. I also write internal tooling, such as a Markdown-to-DOCX report generator, and teach security awareness, with a dedicated track for management.

## 装備 Toolkit

- **Offensive security:** WAPT, ENPT/INPT, vulnerability assessment, red teaming, SSH/SOCKS pivoting, macOS malware analysis
- **Tools:** Burp Suite Pro, Nmap and NSE, Metasploit, SQLMap, OpenVAS, Recon-ng, GoPhish
- **Code security:** SAST with SonarQube, SCA with Snyk, secure coding, hardening
- **Development:** C#, ASP.NET MVC and Core, Python, Rust, SQL, C/C++, Swift (basics), REST APIs, GitLab CI/CD
- **Systems:** Linux, Windows, macOS, Bash, PowerShell, Docker, Caddy, Authelia, Forgejo
- **LLMs:** orchestration of multiple models, local models with Ollama and llama.cpp

## 付録 Appendix

- **Education:** Bachelor's degree in Computer Science for Digital Businesses (L-31), Università Telematica Pegaso, in progress; thesis expected in February 2027
- **Languages:** Italian (native), English C1 (EF SET)
- **Outside work:** CTFs and virtualized labs, experiments such as Linux on an iPhone 8, competitive baseball up to Serie B in the Italian league
