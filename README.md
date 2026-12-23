<p align="right">
  <a href="README.en.md"><img src="https://img.shields.io/badge/EN-English-21262D?style=flat-square&labelColor=161B22" alt="English" /></a>
  <img src="https://img.shields.io/badge/RU-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-512BD4?style=flat-square&labelColor=3B1F9E" alt="Русский" />
</p>

<h1 align="center">Владислав Колесник</h1>

<p align="center">
  .NET Backend Developer &nbsp;&middot;&nbsp; C# / ASP.NET Core / MS SQL Server
</p>

<p align="center">
  <a href="mailto:vladkolesniik@gmail.com"><img src="https://img.shields.io/badge/Email-vladkolesniik%40gmail.com-24292F?style=flat-square&labelColor=161B22" alt="Email" /></a>
  <a href="https://rabota.by/resume/276e5a2fff10c6fd2a0039ed1f556461334570"><img src="https://img.shields.io/badge/Rabota.by-Resume-24292F?style=flat-square&labelColor=161B22" alt="Rabota.by" /></a>
  <a href="https://monkeytype.com/profile/GarNOx21"><img src="https://img.shields.io/badge/Monkeytype-120%20WPM-512BD4?style=flat-square&labelColor=3B1F9E" alt="Monkeytype 120 WPM" /></a>
</p>

---

Учусь на 3-м курсе БГУИР (ФИТУ, «Системы управления информацией»), живу в Минске. Основной фокус — backend на **.NET** и реляционные базы данных. Стараюсь разбираться не только в том, как написать рабочий эндпоинт, но и что происходит ниже: `async`/`await`, память и GC в CLR, транзакции, блокировки и планы запросов в SQL Server.

Английский — **B1** (документация, профильные курсы, переписка). Печатаю **120 WPM** ([Monkeytype](https://monkeytype.com/profile/GarNOx21)).

## Стек

| | |
| :--- | :--- |
| **.NET & Backend** | ![C#](https://img.shields.io/badge/C%23-512BD4?style=flat-square) ![.NET](https://img.shields.io/badge/.NET%2010%20%2F%208-512BD4?style=flat-square) ![ASP.NET Core](https://img.shields.io/badge/ASP.NET%20Core-512BD4?style=flat-square) ![ADO.NET](https://img.shields.io/badge/ADO.NET-512BD4?style=flat-square) ![EF Core](https://img.shields.io/badge/EF%20Core-512BD4?style=flat-square) ![LINQ](https://img.shields.io/badge/LINQ-512BD4?style=flat-square) ![MSTest](https://img.shields.io/badge/MSTest-512BD4?style=flat-square) |
| **БД** | ![MS SQL Server](https://img.shields.io/badge/MS%20SQL%20Server-1F4E79?style=flat-square) ![T-SQL](https://img.shields.io/badge/T--SQL-1F4E79?style=flat-square) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-1F4E79?style=flat-square) ![MySQL](https://img.shields.io/badge/MySQL-1F4E79?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-1F4E79?style=flat-square) |
| **Прочее** | ![C++](https://img.shields.io/badge/C%2B%2B17-30363D?style=flat-square) ![Qt](https://img.shields.io/badge/Qt6-30363D?style=flat-square) ![Python](https://img.shields.io/badge/Python-30363D?style=flat-square) ![Unity](https://img.shields.io/badge/Unity-30363D?style=flat-square) ![JavaScript](https://img.shields.io/badge/Vanilla%20JS-30363D?style=flat-square) ![Git](https://img.shields.io/badge/Git-30363D?style=flat-square) |

## Проекты

### [TypingTrainer](https://github.com/g4rn0x/TypingTrainer)
Веб-тренажер слепой печати. **ASP.NET Core (.NET 10) Minimal API**, чистый **ADO.NET**, **MS SQL Server**, SPA на Vanilla JS (без фреймворков), **53 теста MSTest**. В отдельной ветке `desktop-ado-net` осталась старая десктопная версия на WPF/MVVM.

- Архитектура разделена на `Domain`, `DAL`, `BLL` и `WebApi`; кастомные middleware для ошибок, логирования и rate limiting.
- Поклавишная телеметрия (`Dwell Time`, `Flight Time`) уходит в `Channel<T>`, разбирается в `BackgroundService` через `IServiceScopeFactory` (без Captive Dependency) и сбрасывается в БД пакетом через `SqlBulkCopy`.
- Явные транзакции в ADO.NET и хранимая процедура `sp_SaveTypingSession` с `SET XACT_ABORT ON`.
- Авторизация с PBKDF2-SHA512 (100 000 итераций, 128-битная соль, `FixedTimeEquals`) и подтверждением почты по SMTP.
- Разбор ошибок через расстояние Левенштейна (DP с backtracking), потокобезопасный `Trie`, `QuickSort<T>`, экспорт таблицы лидеров в `.xlsx` (ClosedXML), RU/EN словари.

### [Me and my Blade](https://github.com/g4rn0x/Me-and-my-Blade)
Личный FPS melee action на **C# / Unity 6** (URP, New Input System). Сделал общую для игрока и врагов боевую систему (`MeleeWeapon`, `Health`, `Concentration`, `Parry`): физические триггеры, блок, идеальное парирование, пробитие стойки и AI с адаптивным шансом парирования. Начал проект после *Unity Essentials* и *Junior Programmer* на Unity Learn.

### [SomeFantasyCrap](https://github.com/g4rn0x/SomeFantasyCrap)
Курсовая текстовая приключенческая игра на **C++17**, **Qt6** (`CMake`) и **SQLite**. Тексты, сохранения и статистика лежат в базе; к проекту делал Use Case спецификации и диаграммы в draw.io.

## Что сейчас углубляю

Entity Framework Core (`IQueryable`, `AsNoTracking`, загрузка связей, миграции), многопоточность и синхронизацию в C#, устройство CLR/GC, оптимизацию запросов в SQL Server и алгоритмические задачи на C# (CodeWars / LeetCode). Из смежного знакомы UML/ER/BPMN и процессы Agile/Scrum.
