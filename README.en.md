<p align="right">
  <img src="https://img.shields.io/badge/EN-English-512BD4?style=flat-square&labelColor=3B1F9E" alt="English" />
  <a href="README.md"><img src="https://img.shields.io/badge/RU-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-21262D?style=flat-square&labelColor=161B22" alt="Русский" /></a>
</p>

<h1 align="center">Vladislav Kolesnik</h1>

<p align="center">
  .NET Backend Developer &nbsp;&middot;&nbsp; C# / ASP.NET Core / MS SQL Server
</p>

<p align="center">
  <a href="mailto:vladkolesniik@gmail.com"><img src="https://img.shields.io/badge/Email-vladkolesniik%40gmail.com-24292F?style=flat-square&labelColor=161B22" alt="Email" /></a>
  <a href="https://rabota.by/resume/276e5a2fff10c6fd2a0039ed1f556461334570"><img src="https://img.shields.io/badge/Rabota.by-Resume-24292F?style=flat-square&labelColor=161B22" alt="Rabota.by" /></a>
  <a href="https://monkeytype.com/profile/GarNOx21"><img src="https://img.shields.io/badge/Monkeytype-120%20WPM-512BD4?style=flat-square&labelColor=3B1F9E" alt="Monkeytype 120 WPM" /></a>
</p>

---

3rd-year student at BSUIR (FITU, Information Control Systems), based in Minsk. My main focus is **.NET backend** and relational databases. I like knowing what actually happens beneath an endpoint: `async`/`await`, CLR memory and GC, SQL Server transactions, locking, and query plans.

English **B1** (docs, technical courses, written communication). Typing speed: **120 WPM** ([Monkeytype](https://monkeytype.com/profile/GarNOx21)).

## Stack

| | |
| :--- | :--- |
| **.NET & Backend** | ![C#](https://img.shields.io/badge/C%23-512BD4?style=flat-square) ![.NET](https://img.shields.io/badge/.NET%2010%20%2F%208-512BD4?style=flat-square) ![ASP.NET Core](https://img.shields.io/badge/ASP.NET%20Core-512BD4?style=flat-square) ![ADO.NET](https://img.shields.io/badge/ADO.NET-512BD4?style=flat-square) ![EF Core](https://img.shields.io/badge/EF%20Core-512BD4?style=flat-square) ![LINQ](https://img.shields.io/badge/LINQ-512BD4?style=flat-square) ![MSTest](https://img.shields.io/badge/MSTest-512BD4?style=flat-square) |
| **Databases** | ![MS SQL Server](https://img.shields.io/badge/MS%20SQL%20Server-1F4E79?style=flat-square) ![T-SQL](https://img.shields.io/badge/T--SQL-1F4E79?style=flat-square) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-1F4E79?style=flat-square) ![MySQL](https://img.shields.io/badge/MySQL-1F4E79?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-1F4E79?style=flat-square) |
| **Other** | ![C++](https://img.shields.io/badge/C%2B%2B17-30363D?style=flat-square) ![Qt](https://img.shields.io/badge/Qt6-30363D?style=flat-square) ![Python](https://img.shields.io/badge/Python-30363D?style=flat-square) ![Unity](https://img.shields.io/badge/Unity-30363D?style=flat-square) ![JavaScript](https://img.shields.io/badge/Vanilla%20JS-30363D?style=flat-square) ![Git](https://img.shields.io/badge/Git-30363D?style=flat-square) |

## Projects

### [TypingTrainer](https://github.com/g4rn0x/TypingTrainer)
Web touch-typing trainer built with **ASP.NET Core (.NET 10) Minimal API**, raw **ADO.NET**, **MS SQL Server**, a framework-free Vanilla JS SPA, and **53 MSTest tests**. An archived WPF/MVVM desktop version lives on the `desktop-ado-net` branch.

- Split into `Domain`, `DAL`, `BLL`, and `WebApi`, with custom middleware for exceptions, logging, and rate limiting.
- Keystroke telemetry (`Dwell Time`, `Flight Time`) flows through `Channel<T>` into a `BackgroundService` (resolving scoped repositories via `IServiceScopeFactory` to avoid Captive Dependency) and batch-inserts with `SqlBulkCopy`.
- Explicit ADO.NET transactions and a `sp_SaveTypingSession` stored procedure using `SET XACT_ABORT ON`.
- Auth with PBKDF2-SHA512 (100k iterations, 128-bit salt, `FixedTimeEquals`) and SMTP email verification.
- Mistake analysis via Levenshtein distance (DP + backtracking), a thread-safe `Trie`, generic `QuickSort<T>`, `.xlsx` leaderboard export (ClosedXML), and RU/EN wordlists.

### [Me and my Blade](https://github.com/g4rn0x/Me-and-my-Blade)
Personal first-person melee action game in **C# / Unity 6** (URP, New Input System). Built a shared combat core (`MeleeWeapon`, `Health`, `Concentration`, `Parry`) for player and enemies: physical trigger hitboxes, blocking, deflects, posture breaks, and AI with adaptive parry chance. Started after completing *Unity Essentials* and *Junior Programmer* on Unity Learn.

### [SomeFantasyCrap](https://github.com/g4rn0x/SomeFantasyCrap)
Coursework text adventure game in **C++17**, **Qt6** (`CMake`), and **SQLite**. Narrative content, saves, and stats live in SQLite; also put together Use Case specs and draw.io diagrams for it.

## Currently Digging Deeper Into

Entity Framework Core (`IQueryable`, `AsNoTracking`, loading strategies, migrations), C# concurrency and synchronization, CLR/GC internals, SQL Server query tuning, and C# problem solving (CodeWars / LeetCode). Also comfortable with UML/ER/BPMN modeling and Agile/Scrum workflows.
