# Temporary

Talks and the skills behind them, shared outside the company. Every name that would identify the company, the team or an internal system has been replaced — see [Anonymization](#anonymization).

| Folder                                     | What it is                                                                                                                     |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| [`docs/presentations/`](docs/presentations) | five talk decks: three about a skill of ours, two on a topic (the Veblen effect, the cost of change). Each holds `slides.html`, one WebP per slide and a README with the message of every slide, its sources and its timings. |
| [`skills/`](skills)                         | the four skills the decks talk about, as files: `SKILL.md`, `references/`, `scripts/` and `evals/`.                              |

## Anonymization

| What                    | Name in this repository                                   |
| ----------------------- | --------------------------------------------------------- |
| the company             | `Acme`                                                    |
| the team and its API    | `Billing`, `BillingApi` (a quote-pricing API)             |
| the internal agent runtime | `Aria`                                                 |
| the repository          | `acme/monorepo` on `github.example.com`                   |

The rules, the structure and the examples are untouched; only the names changed. The decks render from their `slides.html` with headless Chrome, then convert to WebP — the command is at the end of each deck README.
