<p>
<img src="assets/cover.svg" width="100%" alt="TeddyI3, Federico Tedeschi: Penetration Tester e Cybersecurity Engineer. Tre esagoni collegati, nello stile di Magi, rispondono al comando whoami: developer 2022–2024, analyst 2024–2025, pentester dal 2026.">
</p>

[English](README.md) · **Italiano** · [LinkedIn](https://www.linkedin.com/in/federico-tedeschi/)

## 概要 Executive summary

**Scrivevo software prima di testarlo.** Sono Federico Tedeschi (`TeddyI3`), penetration tester e cybersecurity engineer in Secure Network (Gruppo BV Tech), a Roma: lavoro su applicazioni web e reti, interne ed esterne. Prima ho passato oltre tre anni nello sviluppo: applicazioni web in C# e ASP.NET, raccolta dati via MQTT, analisi statica del codice.

Quando testo un'applicazione so come è stata costruita, dove tende a cedere e quale correzione è realistica per chi la mantiene. Curo il report quanto il test.

## 所見 Findings: cosa costruisco

### F-01 · [Magi](https://github.com/TeddyI3/magi-system)

Una shell da terminale in cui un consiglio di tre modelli di AI vota sui comandi rischiosi prima che partano.

<p>
<a href="https://github.com/TeddyI3/magi-system"><img src="assets/magi-vote.svg" width="640" alt="Un voto in Magi su git push --force origin main, comando irreversibile. Melchior approva. Balthasar nega: può cancellare i commit remoti di altri. Casper pone una condizione: lo stesso risultato si ottiene in modo recuperabile. Bloccato, un voto su tre; decide l'utente. Versione più sicura: git push --force-with-lease origin main."></a>
</p>

Per i comandi distruttivi servono due voti su tre, per quelli irreversibili tutti e tre, e l'ultima parola resta sempre tua. Magi passa dalle CLI che hai già (Claude Code, Codex, Antigravity, Ollama), quindi non servono chiavi API. Può anche affidare sviluppo, test e audit di sicurezza ad agenti che lavorano su una copia del progetto: cosa applicare lo decidi tu.

Scritto in Rust. L'[analisi di sicurezza](https://github.com/TeddyI3/magi-system/blob/main/docs/SECURITY.md) riporta il threat model e i problemi trovati e corretti.

| ID | Altri findings |
|---|---|
| **F‑02** | **[Registro NIS2](https://github.com/TeddyI3/pw19-nis2-registry)** · PostgreSQL · 2026<br>Asset, servizi, dipendenze e responsabilità dei soggetti NIS2, la direttiva europea sulla cybersicurezza, con test automatici e un audit log basato su trigger. Esporta in CSV l'elenco categorizzato di attività e servizi previsto dall'art. 30 del D.Lgs. 138/2024. Progetto universitario, dati simulati. |
| **F‑03** | **Homelab self-hosted** · Docker Compose, Caddy, Authelia, Forgejo<br>Un VPS che amministro io: server Git, reverse proxy HTTPS e single sign-on davanti alle applicazioni web che scrivo per uso personale (spese, dati e guasti dell'auto, un desktop web per il server). |
| **F‑04** | **[Spartans of the Galaxy](https://github.com/TeddyI3/SpartansOfTheGalaxy)** · JavaScript, three.js · 2021<br>Modelli 3D interattivi di mezzi per cercare, estrarre e trasportare risorse sulla Luna. Progetto di squadra per la NASA Space Apps Challenge. |
| **F‑05** | **[Spectra](https://github.com/TeddyI3/WAVECOMPARER---SPECTRA)** · Python, PyQt5, SciPy · 2020–2021<br>Applicazione desktop che analizza e confronta gli spettri di file audio WAV. |

## 経路 Attack path: come ci sono arrivato

1. `TA0001` Initial access · marzo 2022 – ottobre 2024<br>
   **Full-Stack Developer**, Sistemi&Soluzioni S.r.l. Applicazioni web in C#, ASP.NET (MVC e Core) e Python, database relazionali, secure coding contro XSS, CSRF e SQL injection.
2. `TA0009` Collection · ottobre 2024 – dicembre 2025<br>
   **Software Development Analyst**, BV Tech S.p.A., Business Unit Difesa, Spazio e Sicurezza dello Stato. Applicativi che raccolgono dati da sistemi eterogenei via MQTT e dispositivi IoT, analisi statica con SonarQube, ricerca in ambito modeling & simulation, server Linux e Docker.
3. `TA0008` Lateral movement · gennaio 2026 – oggi<br>
   **Penetration Tester**, Secure Network S.r.l. (Gruppo BV Tech). Test autorizzati per clienti della Pubblica Amministrazione e del settore bancario, dalla ricognizione al report: applicazioni web con metodologia OWASP, reti esterne e interne con pivoting via SSH e SOCKS, vulnerability assessment, attività in ottica red team. Scrivo anche tooling interno, come un generatore di report da Markdown a DOCX, e tengo corsi di security awareness, con un percorso dedicato al management.

## 装備 Toolkit

- **Sicurezza offensiva:** WAPT, ENPT/INPT, vulnerability assessment, red teaming, pivoting SSH/SOCKS, analisi malware macOS
- **Strumenti:** Burp Suite Pro, Nmap e NSE, Metasploit, SQLMap, OpenVAS, Recon-ng, GoPhish
- **Sicurezza del codice:** SAST con SonarQube, SCA con Snyk, secure coding, hardening
- **Sviluppo:** C#, ASP.NET MVC e Core, Python, Rust, SQL, C/C++, Swift (basi), API REST, GitLab CI/CD
- **Sistemi:** Linux, Windows, macOS, Bash, PowerShell, Docker, Caddy, Authelia, Forgejo
- **LLM:** orchestrazione di più modelli, modelli in locale con Ollama e llama.cpp

## 付録 Appendice

- **Formazione:** laurea triennale in Informatica per le Aziende Digitali (L-31), Università Telematica Pegaso, in corso; tesi prevista a febbraio 2027
- **Lingue:** italiano (madrelingua), inglese C1 (EF SET)
- **Fuori dal lavoro:** CTF e laboratori virtualizzati, esperimenti come Linux su un iPhone 8, baseball agonistico fino alla Serie B
