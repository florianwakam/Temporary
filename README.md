# Temporary

Talks and the skills behind them, shared outside the company. Every name that would identify the company, the team or an internal system has been replaced — see [Anonymization](#anonymization).

| Folder                                     | What it is                                                                                                                     |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| [`docs/presentations/`](docs/presentations) | twelve talk decks: three about a skill of ours, nine on a topic (the Veblen effect, the cost of change, .NET 11 and C# 15, the security of public agent skills, formal verification, Amdahl's law and AI, AI and team speed, desire paths, Brooks's law and AI agents). Each holds `slides.html`, one WebP per slide and a README with the message of every slide, its sources and its timings. |
| [`skills/`](skills)                         | the four skills the decks talk about, as files: `SKILL.md`, `references/`, `scripts/` and `evals/`.                              |

## Anonymization

| What                    | Name in this repository                                   |
| ----------------------- | --------------------------------------------------------- |
| the company             | `Acme`                                                    |
| the team and its API    | `Billing`, `BillingApi` (a quote-pricing API)             |
| the repository          | `acme/monorepo`                                           |
| the other internal systems | `ContractApi`, `FileExport`, the `Broker portal`      |
| colleagues               | `Engineer A` to `Engineer O`                              |

The rules, the structure and the examples are untouched; only the names changed. The decks render from their `slides.html` with headless Chrome, then convert to WebP — the command is at the end of each deck README.
