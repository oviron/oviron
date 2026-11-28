### Hi, I'm Dmitry (`oviron`)

Building native desktop & mobile tools, network utilities, and developer MCP servers.

---

## <img src="https://raw.githubusercontent.com/oviron/flint/main/assets/icon-1024.png" width="26" height="26" align="absmiddle">&nbsp; Flint Ecosystem

Open-source proxy clients for macOS, Windows, and Android built on the **mihomo** core — native UI, zero ads, zero telemetry.

```mermaid
flowchart LR
  FD["<b>oviron/flint</b><br/>macOS · Windows"] --> MH
  FA["<b>oviron/flint-android</b><br/>Android app"] --> LM["<b>oviron/libmihomo-android</b><br/>Android JNI .aar"]
  LM -. "stable: upstream" .-> UP["MetaCubeX/mihomo"]
  LM -. "compat/full builds" .-> MH["<b>oviron/mihomo</b><br/>temporary patchset"]
  MH --> UT["<b>oviron/utls</b><br/>temporary patchset"]
  MH -. "rebased onto" .-> UP
```

| Repository | Description | Role |
| :--- | :--- | :--- |
| **[oviron/flint](https://github.com/oviron/flint)** | Native desktop proxy client (macOS AppKit & Windows WPF) over a shared Go engine | Standalone app |
| **[oviron/flint-android](https://github.com/oviron/flint-android)** | Android Material 3 proxy client running mihomo via native JNI | Standalone app |
| **[oviron/libmihomo-android](https://github.com/oviron/libmihomo-android)** | Standalone GPL-3.0 Android JNI `.aar` library (`libclash.so`, 16 KB aligned) | Standalone library |
| **[oviron/mihomo](https://github.com/oviron/mihomo)** | Layered patchset on `MetaCubeX/mihomo` (`utls` / `compat` / `full`) for Xray-core 26.11.9 interop | Temporary bridge until upstream catches up |
| **[oviron/utls](https://github.com/oviron/utls)** | Firefox 158, Chrome 155, P-256 key-share & zstd CVE fixes on `MetaCubeX/utls` | Temporary bridge until upstream catches up |

> `oviron/mihomo` and `oviron/utls` are **temporary upstream patchsets** — every patch is dropped on rebase as soon as upstream merges an equivalent.

---

## Other Projects

**Desktop & System Utilities**
- **[AyuGramDesktop](https://github.com/oviron/AyuGramDesktop)** — Maintained AyuGram Desktop fork rebased onto Telegram Desktop 7.2.5.
- **[Awake](https://github.com/oviron/Awake)** — Native macOS keep-awake app with thermal cutoff, verified power state, and authenticated helper.
- **[SnipFix](https://github.com/oviron/SnipFix)** — Exact screenshot colors on Windows with HDR enabled.
- **[Switchy](https://github.com/oviron/Switchy)** — 19 KB runtime-free Caps Lock keyboard layout switcher for Windows.
- **[lumen-webos](https://github.com/oviron/lumen-webos)** — GPU-light tvOS-style home screen for rooted LG webOS TVs.

**Developer & MCP Tools**
- **[teamclaude](https://github.com/oviron/teamclaude)** — Multi-account proxy for Claude Code & Codex with quota rotation.
- **[slack-personal-mcp](https://github.com/oviron/slack-personal-mcp)** — MCP server for Slack on personal user tokens.
- **[zerro-mcp](https://github.com/oviron/zerro-mcp)** & **[zenmoney-mcp](https://github.com/oviron/zenmoney-mcp)** — Envelope budgeting & ZenMoney MCP servers.
- **[openrouter-admin-mcp](https://github.com/oviron/openrouter-admin-mcp)** — OpenRouter management API MCP server.
- **[whatsapp-mcp](https://github.com/oviron/whatsapp-mcp)** — Fork with bridge timeouts, quoted replies, and `@mentions`.

---

<sub><b>Release GPG key fingerprint:</b> <code>1139 C91B 6525 883E 6783 DCF0 4A94 DA48 8A4C 5033</code></sub>
