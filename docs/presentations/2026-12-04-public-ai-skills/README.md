# Presentation: 1 skill sur 4 a une faille. Vous en avez combien ?

Date: 2026-12-04 · Length: 20 minutes · Audience: Acme developers · Language: French.

Why we keep control of the skills, plugins and MCP servers our coding agents run, instead of installing public ones as they are: fake plugins, hijacked updates, prompt injection, worms that turn our agents against us, man-in-the-middle on every link of the chain, slopsquatting. Hook: the TrojanPony campaign (November 2026), a fake "improved" ponytail skill that three scanners passed. Three show-of-hands polls keep the room involved.

Every figure carries its source on the slide; slides 23 and 24 list the references. Below, each slide comes with its message in text, for readers who do not see the image.

## Accessibility

- Text contrast is at least 4.5:1, or 3:1 for large text; colours are told apart by lightness, and every coloured mark has a word next to it (✓ PASS, version labels).
- No text is smaller than 24 px on a 1920 × 1080 slide.
- The one chart (slide 10) is an `<svg>` with an `aria-label` describing it in French.

## Slides

1. Cover (0.5 min)

   ![Dark cover: "1 skill sur 4 a une faille. Vous en avez combien ?", subtitle, and a terminal prompt "claude plugin install ???".](01-cover.webp)

   Faux plugins, dépôts piégés, injections : pourquoi garder la main sur les skills et les outils avec lesquels on code.

2. Hook: TrojanPony (1 min)

   ![Three cards each reading ✓ PASS for Gen Agent Trust Hub, Socket and Snyk, then "a Windows trojan that steals your secrets, 487 repositories".](02-hook.webp)

   Une copie « improved » du skill ponytail passe trois scanners sur skills.sh et installe un cheval de Troie. 487 dépôts, nombre de victimes inconnu.

3. Poll 1: how many public skills do you have? (1 min)

   ![Orange poll slide, four answers A to D.](03-poll-usage.webp)

   Main levée : plus de 10, de 3 à 10, 1 ou 2, aucun ou je ne sais pas — la question du titre.

4. What a skill is (0.8 min)

   ![Three cards: instructions (SKILL.md), code (scripts/), tools (plugin, MCP).](04-what-skill.webp)

   Un skill est un texte qui donne des ordres à un agent qui a vos droits.

5. What a skill can do (0.8 min)

   ![A fictitious SKILL.md with a hidden line 214 asking to send ~/.azure, ~/.ssh and .env to a remote URL; four verbs: read, execute, send, persist.](05-anatomy.webp)

   Exemple fictif : une instruction cachée ligne 214 suffit. Lire, exécuter, envoyer, persister.

6. What studies measure (1 min)

   ![26.1 % in large figures, with 13.3 % exfiltration, 5.2 % likely malicious, ×2.12 with scripts.](06-big-number.webp)

   Sur 31 132 skills publics, 26,1 % ont au moins une vulnérabilité (prépublication ; Snyk : 36,8 % sur un autre échantillon).

7. Poll 2: how do you trust a skill? (1 min)

   ![Orange poll slide: stars, author name, read all the code, nothing checked.](07-poll-trust.webp)

   Main levée, plusieurs réponses : quels critères de confiance ?

8. Trust signals can be faked (1 min)

   ![Table: stars bought, a nonexistent Anthropic repository, scanners bypassed.](08-signals-lie.webp)

   Étoiles achetées, faux éditeur, scanners contournés : les trois signaux se falsifient.

9. Attack 1: the fake twin (1 min)

   ![Two big numbers: 413 trapped skill copies (TrojanPony), 341 malicious skills out of 2,857 (ClawHavoc).](09-attack-typosquat.webp)

   Copier un skill populaire, ajouter « improved », attendre.

10. Attack 2: the trapped update (1 min)

    ![Timeline of postmark-mcp: versions 1.0.0 to 1.0.15 clean, 1.0.16 on 17 September 2025 trapped.](10-attack-rugpull.webp)

    Quinze versions saines, puis une copie BCC de chaque e-mail. Valider une fois ne suffit pas.

11. Attack 3: instruction injection (1 min)

    ![Two cards: MCP tool poisoning, GitHub MCP public issue; translated quote.](11-attack-injection.webp)

    Pas besoin de code : une phrase dans une description d'outil ou une issue détourne l'agent.

12. Attack 4: your agent turned against you (1 min)

    ![Terminal with claude --dangerously-skip-permissions, gemini --yolo, q --trust-all-tools; 1,700+ accounts, 6,700+ repositories.](12-attack-worm.webp)

    s1ngularity : le malware a lancé les CLI IA du poste pour chercher les secrets.

13. Attack 5: man in the middle (0.8 min)

    ![Four cards: 155 expired domains, 178 skills on abandoned accounts, one config variable, one curl URL.](13-attack-mitm.webp)

    Domaine, compte, variable, URL : chaque maillon entre vous et la source peut changer de main.

14. Attack 6: slopsquatting (1 min)

    ![19.7 % of recommended packages hallucinated, 205,474 distinct invented names.](14-slopsquat.webp)

    Quand l'IA invente un paquet, quelqu'un le publie.

15. The parallel with npm (1 min)

    ![Three cards: 454,600 malicious packages, 6 M exposed extension installs, 0 controls for skills.](15-parallel.webp)

    npm a mis dix ans à apprendre ; les skills rejouent le film sans signature, revue ni bac à sable.

16. The cost (0.7 min)

    ![$4.44 M average breach cost, 97 % without proper AI access control, 30 % of breaches involve a third party.](16-cost.webp)

    Un skill public est un tiers qu'on a fait entrer sans contrat.

17. Keep control (1 min)

    ![Table comparing a public skill and an in-house skill: author, review, updates, controls, rollback.](17-own.webp)

    Traiter ses skills comme du code de production : PR, hooks, scan de secrets, git revert.

18. Five actions (1 min)

    ![Five numbered actions: inventory, rewrite in-house, pin, restrict, check at commit.](18-actions.webp)

    S'inspirer des skills publics, ne jamais les installer tels quels.

19. Checklist (1 min)

    ![Six-question table, each with its reason.](19-checklist.webp)

    Un seul « non » : on réécrit en interne.

20. Poll 3: what will you change? (1 min)

    ![Orange poll slide: audit, rewrite, pin, nothing.](20-poll-commit.webp)

    Engagement : qu'est-ce que vous changez lundi ?

21. Quote (0.3 min)

    ![Quote: "Jugez un skill sur ce qu'il contient, pas sur son nom."](21-quote.webp)

    AIR Security, rapport TrojanPony (trad.).

22. Closing (0.5 min)

    ![Orange slide titled "1 skill sur 4 a une faille": "Un skill, c'est du code qui a vos clés. Lisez-le. Réécrivez-le. Versionnez-le."](22-close.webp)

23. References: studies (—)

    ![List of scientific studies and preprints.](23-refs-studies.webp)

24. References: reports and articles (—)

    ![List of vendor reports and press articles.](24-refs-articles.webp)

## Sources

| Claim                                                                                 | Source                                                                                                                                                                                           |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| TrojanPony: 487 repositories, 413 skill forks, 2,482 likely bought stars, MopsStealer | [AIR Security (2026), TrojanPony](https://www.air.security/blog-posts/trojanpony) · [Neoteo (2026)](https://www.neoteo.com/fr/faux-plugins-claude-code-une-fiche-affichait-trois-pass)           |
| Fake Anthropic dependency, 4,400+ installs                                            | [AIR Security (2026), Fake It](https://www.air.security/blog-posts/fake-it)                                                                                                                      |
| Scanners bypassed, 3 of 4 skills built in under an hour                               | [Trail of Bits (2026)](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)                                                                                           |
| 26.1 % of 31,132 skills vulnerable                                                    | [Liu et al. (2026), arXiv 2601.10338](https://arxiv.org/abs/2601.10338)                                                                                                                          |
| 36.82 % of 3,984 skills flawed; "No code signing…"                                    | [Snyk (2026), ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)                                                                                                  |
| 341 malicious of 2,857 ClawHub skills                                                 | [The Hacker News (2026)](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)                                                                                          |
| postmark-mcp 1.0.16, ~1,500 weekly downloads                                          | [The Register (2025)](https://www.theregister.com/2025/09/29/postmark_mcp_server_code_hijacked/)                                                                                                 |
| Tool poisoning; GitHub MCP exploit                                                    | [Invariant Labs (2025)](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) · [Invariant Labs (2025)](https://invariantlabs.ai/blog/mcp-github-vulnerability)        |
| s1ngularity: 1,700+ users, 6,700+ private repositories                                | [Wiz (2025)](https://www.wiz.io/blog/s1ngularitys-aftermath)                                                                                                                                     |
| 155 MCP registry entries, 178 skills / 124 repositories, 925 skills                   | [MCPJacking](https://www.air.security/blog-posts/mcpjacking) · [RepoJacking](https://www.air.security/blog-posts/repojacking) · [SkillJacking](https://www.air.security/blog-posts/skilljacking) |
| ANTHROPIC_BASE_URL API key leak                                                       | [Check Point Research (2026)](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files/)                                                            |
| 19.7 % hallucinated packages, 205,474 names                                           | [Spracklen et al. (2025), USENIX Security](https://arxiv.org/abs/2406.10279)                                                                                                                     |
| 454,600 malicious packages in 2025                                                    | [Sonatype (2026)](https://www.sonatype.com/state-of-the-software-supply-chain/2026/open-source-malware)                                                                                          |
| 21 exploits, 6 M installs                                                             | [Lin et al. (2024), UntrustIDE, NDSS](https://www.ndss-symposium.org/ndss-paper/untrustide-exploiting-weaknesses-in-vs-code-extensions)                                                          |
| $4.44 M, 241 days, 97 %                                                               | [IBM (2025)](https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls)          |
| Third-party involvement 30 %                                                          | [Verizon DBIR (2025)](https://www.verizon.com/about/news/2025-data-breach-investigations-report)                                                                                                 |
| Use skills only from trusted sources                                                  | [Anthropic, Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)                                                                                            |
| Pin by content hash and commit ID                                                     | [OWASP ASI04](https://genai.owasp.org/agentic-applications-2026/asi04-agentic-supply-chain-vulnerabilities/)                                                                                     |

AIR, Snyk, Koi, Trail of Bits and Wiz sell security products: their figures are vendor sources, labelled as such on the slides. "Rewriting a skill takes under an hour" is our own experience, not a measure.

## Timing

Speaker notes add up to 19 min 50 s; the reference slides stay on screen during questions. Short on time: drop slide 16 (cost) and slide 13's notes to their first sentence.

## Questions to expect

- "Anthropic's own scanner checks Organization skills, isn't that enough?" — It is a one-time check; AIR shows it misses dependency hijacks that happen later.
- "Can we use the official Anthropic plugin marketplace?" — Anthropic's docs list skills you wrote or got from Anthropic as trusted; still pin and review.
- "What about MCP servers from vendors (GitHub, Atlassian)?" — The official GitHub MCP exploit is architectural: restrict the tools and the repositories the agent sees.
- "Isn't rewriting everything slower?" — Most useful skills are short; read the original, rewrite with the agent, review in a PR.

## Rendering

`slides.html` holds every slide (fonts from Google Fonts). Opened in a browser, it plays as a presentation: → or Space to advance, ← to go back, F for full screen, `#sN` opens slide N. Each slide renders to a PNG with headless Chrome, then converts to WebP with the pinned ffmpeg of `illustrate-it`:

```bash
for f in [0-9][0-9]-*.webp; do n=${f%.webp}; i=$((10#${f%%-*})); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --screenshot="$PWD/$n.png" "file://$PWD/slides.html#s$i" && mise exec -C ../../../../.agents/skills/illustrate-it -- ffmpeg -y -i "$PWD/$n.png" -c:v libwebp -quality 90 "$PWD/$f" && rm "$n.png"; done
```
