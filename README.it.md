[English](README.md) · **Italiano** · Il progetto da aprire per primo: [Magi](https://github.com/TeddyI3/magi-system)

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.svg">
  <img src="assets/cover-light.svg" width="740" alt="Terminale che esegue nmap -sV d4m0cl3. Porte aperte: 443 pentest di applicazioni web, 445 pentest di reti interne, 1080 pivoting socks, 1883 mqtt / iot, 5432 registro nis2. Federico Tedeschi, Penetration Tester · Cybersecurity Engineer. Scrivevo software prima di testarlo.">
</picture>
</p>

## Executive summary: chi sono

Sono **Federico Tedeschi** (`d4m0cl3`), **Penetration Tester e Cybersecurity Engineer** a Roma: faccio penetration test su applicazioni web e reti, interne ed esterne, in Secure Network (Gruppo BV Tech). Alla sicurezza offensiva sono arrivato dallo sviluppo: oltre tre anni tra applicazioni web in C# e ASP.NET, raccolta dati via MQTT e analisi statica del codice. Quando testo un'applicazione so come è stata costruita, dove tende a cedere e quale correzione è realistica per chi la mantiene: per questo curo il report quanto il test.

**[Magi, una shell in cui modelli di AI votano sui comandi rischiosi](https://github.com/TeddyI3/magi-system)** · [LinkedIn](https://www.linkedin.com/in/federico-tedeschi/)

## Attack path: il mio percorso

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/attack-path-dark.svg">
  <img src="assets/attack-path-light.svg" width="740" alt="Tre tappe collegate. 2022, Sistemi&amp;Soluzioni: scrivo codice. 2024, BV Tech: inizio ad analizzarlo. 2026, Secure Network: attacco applicazioni e reti.">
</picture>
</p>

Apri un ruolo per i dettagli, dal più recente.

<details>
<summary><strong>Penetration Tester</strong>, Secure Network S.r.l. (Gruppo BV Tech) · gennaio 2026 – oggi</summary>

Test di sicurezza autorizzati per clienti della Pubblica Amministrazione e del settore bancario, dalla ricognizione alla consegna del report.

- Web Application Penetration Test (WAPT) con metodologia OWASP
- Penetration test infrastrutturali esterni e interni (ENPT/INPT), con pivoting tramite tunnel SSH e proxy SOCKS
- Vulnerability assessment e attività in ottica red team
- Report tecnici ed executive, con evidenze e remediation
- Tooling interno per reporting e delivery, tra cui un generatore di report da Markdown a DOCX
- Docenza nel corso di Information Security Awareness: 3 sessioni da 6 ore, con un percorso dedicato al management

</details>

<details>
<summary><strong>Software Development Analyst</strong>, BV Tech S.p.A. · ottobre 2024 – dicembre 2025</summary>

Business Unit Difesa, Spazio e Sicurezza dello Stato.

- Applicativi per raccogliere dati da sistemi eterogenei in ambito cybersecurity, via MQTT e dispositivi IoT
- Analisi statica del codice con SonarQube
- Ricerca in ambito modeling & simulation
- Gestione di server Linux e di servizi containerizzati con Docker

</details>

<details>
<summary><strong>Full-Stack Developer</strong>, Sistemi&amp;Soluzioni S.r.l. · marzo 2022 – ottobre 2024</summary>

- Applicazioni web in C#, ASP.NET (MVC e Core) e Python
- Architetture MVC, MVVM e a microservizi
- Progettazione, implementazione e ottimizzazione di database relazionali
- Secure coding: prevenzione di XSS, CSRF e SQL injection
- Supporto tecnico e manutenzione

</details>

## Findings: i miei progetti

Continuo a scrivere codice: tooling interno al lavoro, progetti miei qui su GitHub.

### F-01 · Magi

Shell da terminale con un consiglio di tre modelli di AI, usati tramite le CLI già installate (Claude Code, Codex, Antigravity, Ollama) e quindi senza chiavi API. Prima di eseguire un comando rischioso lo mette ai voti: per quelli distruttivi servono due voti su tre, per quelli irreversibili tutti e tre. Può affidare sviluppo, test e audit di sicurezza ad agenti che lavorano su una copia del progetto; cosa applicare lo decide sempre l'utente.

**Stack:** Rust · 2026<br>
**Evidenza:** [TeddyI3/magi-system](https://github.com/TeddyI3/magi-system)

### F-02 · Registro NIS2

Base dati relazionale per censire asset, servizi, dipendenze e responsabilità dei soggetti NIS2, la direttiva europea sulla cybersicurezza. Esporta in CSV l'elenco categorizzato di attività e servizi previsto dall'art. 30 del D.Lgs. 138/2024. Audit log con trigger, test automatici e documentazione tecnica. È il mio Project Work universitario; i dati sono simulati.

**Stack:** PostgreSQL · 2026<br>
**Evidenza:** [TeddyI3/pw19-nis2-registry](https://github.com/TeddyI3/pw19-nis2-registry)

### F-03 · Homelab self-hosted

Un VPS che amministro io: server Git, reverse proxy HTTPS e single sign-on davanti ai servizi. Ci girano le applicazioni web che scrivo per uso personale: una per spese ed entrate, una per tenere traccia di dati e guasti dell'auto e un desktop web da cui gestire il server.

**Stack:** Linux · Docker Compose · Caddy · Authelia · Forgejo

### F-04 · Spartans of the Galaxy

Progetto di squadra per la NASA Space Apps Challenge 2021, sfida "Virtual Planetary Exploration v2.0": una pagina web con modelli 3D interattivi di mezzi per cercare, estrarre e trasportare risorse sulla Luna.

**Stack:** JavaScript · three.js · 2021<br>
**Evidenza:** [TeddyI3/SpartansOfTheGalaxy](https://github.com/TeddyI3/SpartansOfTheGalaxy)

### F-05 · Spectra

Applicazione desktop che analizza e confronta gli spettri di file audio WAV.

**Stack:** Python · PyQt5 · SciPy · 2020–2021<br>
**Evidenza:** [TeddyI3/WAVECOMPARER---SPECTRA](https://github.com/TeddyI3/WAVECOMPARER---SPECTRA)

## Toolkit: le mie competenze

| Ambito | Competenze e strumenti |
|---|---|
| **Sicurezza offensiva** | WAPT, ENPT/INPT, vulnerability assessment, red teaming, pivoting SSH/SOCKS, analisi malware macOS |
| **Strumenti** | Burp Suite Pro, Nmap e NSE, Recon-ng, OpenVAS, SQLMap, Metasploit, GoPhish |
| **Sicurezza del codice** | SAST con SonarQube, SCA con Snyk, secure coding, hardening |
| **Sviluppo** | C#, ASP.NET MVC e Core, Python, SQL, C/C++, Swift (basi), API REST, Git, GitFlow, GitLab CI/CD |
| **Sistemi** | Linux, Windows, macOS, Bash, Zsh, PowerShell, Docker, VirtualBox, VMware |
| **Servizi e protocolli** | Caddy, Authelia, Forgejo, MQTT |
| **LLM** | Orchestrazione di più modelli, modelli in locale con Ollama e llama.cpp |

## Appendice: formazione, lingue, fuori dal lavoro

**Formazione**

- **Laurea triennale in Informatica per le Aziende Digitali (L-31)**, Università Telematica Pegaso: da febbraio 2025, tesi prevista a febbraio 2027
- **Informatica e Comunicazione Digitale**, Università degli Studi di Bari Aldo Moro: 2020–2024, percorso non concluso
- **Diploma, indirizzo Scienze Applicate**, IIS Maria Pia, Taranto: 2013–2018

**Lingue:** italiano (madrelingua), inglese C1 (EF SET).

**Fuori dal lavoro:** CTF e laboratori virtualizzati, esperimenti come Linux su un iPhone 8, baseball agonistico fino alla Serie B.
