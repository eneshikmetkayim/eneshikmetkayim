# Enes Hikmet Kayim

```text
+------------------------------------------------------------------------------+
| ENES HIKMET KAYIM                                         SOFTWARE ENGINEER  |
|------------------------------------------------------------------------------|
| SYSTEMS / DEVELOPER TOOLING / NATIVE WINDOWS / API ENGINEERING               |
|                                                                              |
|    [ PROBLEM ] ----> [ DESIGN ] ----> [ BUILD ] ----> [ VERIFY ]             |
|                                                                              |
+------------------------------------------------------------------------------+
```

I build software across systems engineering, developer platforms, native Windows
applications, runtimes, API clients, and protocol-level tooling.

I care about clear architecture, predictable behavior, efficient resource use,
and verification that reflects what the software actually does. I prefer
documented boundaries and honest limitations over impressive-sounding claims.

## Engineering map

```text
                         +----------------------+
                         |    REAL PROBLEM      |
                         +----------+-----------+
                                    |
                         +----------v-----------+
                         |   SYSTEM DESIGN     |
                         +----------+-----------+
                                    |
               +--------------------+--------------------+
               |                    |                    |
       +-------v-------+    +-------v--------+    +------v-------+
       | NATIVE APPS   |    | RUNTIMES       |    | API / PROTOCOL|
       | Windows       |    | Rust / managed |    | HTTP / SIP   |
       +-------+-------+    +-------+--------+    +------+-------+
               |                    |                    |
               +--------------------+--------------------+
                                    |
                         +----------v-----------+
                         | TEST / MEASURE /      |
                         | DOCUMENT              |
                         +----------------------+
```

## Selected work

```text
~/projects
|
|-- forge/                  Rust-native Windows developer platform
|-- kern/                   Windows system and driver utility
|-- Tefas-API/              Multi-language, pure-HTTP API clients
|-- microfortypescript/     TypeScript SIP and softphone logic
```

### [FORGE](https://github.com/eneshikmetkayim/forge)

A Rust-native developer platform for Windows. Its scope includes a custom
native desktop UI stack, Rust application and service frameworks, an
independently implemented managed runtime, and the tooling required to build,
inspect, test, and package software.

**Focus:** Rust, Windows internals, native UI, runtime engineering, developer tools.

### [KERN](https://github.com/eneshikmetkayim/kern)

A Windows desktop utility focused on driver workflows, OEM driver backup and
restore, hardware diagnostics, and carefully guarded system tuning.

**Focus:** Windows, .NET, hardware diagnostics, reliability, safe operations.

### [TEFAS API](https://github.com/eneshikmetkayim/Tefas-API)

Pure-HTTP clients for TEFAS data, using official JSON endpoints without browser
automation. The project keeps a consistent client model across six languages.

**Focus:** Rust, Python, TypeScript, Go, C#, Java, API design, cross-language parity.

### [MicroSIP TypeScript](https://github.com/eneshikmetkayim/microfortypescript)

A standalone TypeScript adaptation of MicroSIP's protocol and application logic,
including SIP messaging, call-state handling, CLI and web interfaces, and
loopback-based protocol tests.

**Focus:** TypeScript, SIP, networking, protocol implementation, test automation.

## Technical landscape

**Languages across my projects**

`Rust` / `C#` / `TypeScript` / `JavaScript` / `Python` / `Go` / `Java`

**Engineering areas**

- Systems programming and runtime internals
- Native Windows applications and desktop UI
- HTTP APIs, integrations, and network protocols
- Developer tooling, automation, and build systems
- Testing, compatibility work, and reproducible verification

## How I approach engineering

- **Make boundaries explicit.** Keep responsibilities separated and interfaces understandable.
- **Prefer the right foundation.** Choose native tools when they provide a real advantage.
- **Verify behavior.** Use tests, smoke checks, compatibility fixtures, and measurable results.
- **Respect constraints.** Account for performance, resource usage, security, and maintainability.
- **Document the gaps.** Make unfinished work and unsupported cases visible.

## Current focus

Rust-first systems development, native Windows software, runtime engineering,
and practical developer tools.

## Connect

- **GitHub:** [@eneshikmetkayim](https://github.com/eneshikmetkayim)
- **LinkedIn:** [eneshenderson](https://linkedin.com/in/eneshenderson)
- **Discord:** [eneshenderson](https://discord.com/users/eneshenderson)

```text
+------------------------------------------------------------------------------+
| BUILD WITH INTENT. VERIFY WITH EVIDENCE. DOCUMENT THE TRADE-OFFS.            |
+------------------------------------------------------------------------------+
```
