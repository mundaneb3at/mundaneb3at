# Bardia Shahabadi

Electrical Engineering student at UVic who builds things.
I make small AI-workflow tools and offline STEM simulators, each with a check you can run.

Code is written with AI under my direction.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mundaneb3at/ai-starter-kit/master/docs/diagrams/system-architecture-dark.svg">
  <img alt="System architecture diagram" src="https://raw.githubusercontent.com/mundaneb3at/ai-starter-kit/master/docs/diagrams/system-architecture-light.svg">
</picture>

**3D tour:** [mundaneb3at.github.io/showroom](https://mundaneb3at.github.io/showroom/) (click Play; static poster if motion is reduced)

## Pins

| # | Repo | One line |
|---|---|---|
| 1 | [AI-Starter-Kit](https://github.com/mundaneb3at/ai-starter-kit) | **Kits Hub + Agent Harness:** one-script Windows workspace for AI coding tools |
| 2 | learning-harness-public | Predict first, then check blind; includes the [sim-maker-kit](https://github.com/mundaneb3at/sim-maker-kit) simulators |
| 3 | [session-backbone](https://github.com/mundaneb3at/session-backbone) | Stdlib CLI tools: export integrity, transcript conversion, thread ledger |
| 4 | [brain-index](https://github.com/mundaneb3at/brain-index) | Local word index: one remembered term back to the source note |
| 5 | [coach-cue-engine](https://github.com/mundaneb3at/coach-cue-engine) | Reminder engine that claims each cue by stable ID, so retries never duplicate |

Every pin is one stop in the [3D showroom](https://mundaneb3at.github.io/showroom/).

## Agent Harness (inside AI-Starter-Kit)

Tools that sit around an agent run. They keep their own repos and URLs, and are listed in the [Kits Hub](https://github.com/mundaneb3at/ai-starter-kit/blob/master/docs/KITS-HUB.md) instead of taking a pin:

- [ai-courier](https://github.com/mundaneb3at/ai-courier): gate that checks every manifest and SHA-256 digest before an agent hand-off lands.
- [codex-token-tracker](https://github.com/mundaneb3at/codex-token-tracker): terminal report of quota use per model, totals reconciled.
- panel-kit (switchboard): dependency-free PowerShell status board built from a markdown table.
- ntfy-signal-bridge: quiet phone alerts for milestones only.

## learning-harness-public

Predict first, then check: blind answer checks plus offline STEM simulators.

- Blind checker (`blind_check`): answer keys stored as salted SHA-256 only
- Simulators: [sim-maker-kit](https://github.com/mundaneb3at/sim-maker-kit), one HTML file each
- Research method: [Deep Research Protocol Lite](https://github.com/mundaneb3at/ai-starter-kit/blob/master/docs/DEEP-RESEARCH-PROTOCOL-LITE.md)
- Study skills (`tutor`, `quiz-me`) and the full map: [ai-starter-kit Kits Hub](https://github.com/mundaneb3at/ai-starter-kit/blob/master/docs/KITS-HUB.md)

## How each repo reads

- **Top README:** a 5-second picture of what it does and one command to check it.
- **`docs/` + `AGENTS.md`:** the deep layer, written for AI agents and anyone who wants the detail.
