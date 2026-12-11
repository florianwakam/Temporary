# Presentation: Loi d’Amdahl : l’IA nous fait-elle vraiment livrer plus vite ?

Date: 2026-12-09 · Length: 10 minutes · Audience: Acme developers · Language: French. Presenter: Florian METOZ, Billing team.

Amdahl's law applied to delivery: if writing code is a third of the week, even an infinitely fast AI caps the gain at 1.5×. What the measures say (METR 2025 then late 2025, DORA, Faros, Atlassian 2026), where the bottleneck moves (review, decisions), and five actions to really deliver faster. One show-of-hands poll opens the talk.

## Accessibility

- Text contrast is at least 4.5:1; colour never carries meaning alone, every figure has its words next to it.
- No text is smaller than 24 px on a 1920 × 1080 slide.
- Each slide is a `<section>` with an `aria-label`; speaker notes are in `<aside>`.

## Slides

1. Loi d’Amdahl : l’IA nous fait-elle vraiment livrer plus vite ? (0.5 min)

   ![Loi d'Amdahl : l'IA nous fait-elle vraiment livrer plus vite ?](01-loi-amdahl-ia.webp)

   Se présenter. Écran partagé : seulement le titre.

2. Depuis que vous codez avec l’IA, livrez-vous plus vite ? (1.1 min)

   ![Sondage : livrez-vous plus vite avec l'IA ?](02-sondage-livrez-plus.webp)

   Faire lever les mains, laisser 5 secondes, commenter : « beaucoup de mains ». PAUSE.

3. Trois faits que personne ne conteste (0.6 min)

   ![Trois faits de départ](03-trois-faits-depart.webp)

   Poser les prémisses avant d’argumenter, pour ne pas les retrouver en objections. Un : livrer, c’est une chaîne.

4. Loi d’Amdahl (n. f., 1967) (0.8 min)

   ![Loi d'Amdahl : définition](04-loi-amdahl-definition.webp)

   Gene Amdahl, IBM, 1967 : il parlait de processeurs parallèles. La partie séquentielle d’un programme borne le gain, quel que soit le nombre de processeurs.

5. Si le code pèse un tiers, le gain plafonne à 1,5× (0.8 min)

   ![Calcul : semaine de 35 heures](05-calcul-semaine-35.webp)

   Le calcul de la vidéo qui m’a inspiré. 35 heures, un tiers de code (Tidelift mesurait 32 % en 2019), 11,7 heures.

6. Chez Microsoft, le plafond tombe à 1,12× (0.8 min)

   ![Le plafond dépend de p, pas de s](06-plafond-depend-p.webp)

   Le chiffre clé. Microsoft a demandé à 484 développeurs comment ils avaient passé leur semaine : environ 11 % à coder de nouvelles fonctionnalités.

7. L’IA rend du temps. La relecture et l’organisation le reprennent. (0.7 min)

   ![L'IA rend du temps, la relecture et l'organisation le reprennent](07-ia-rend-temps.webp)

   Amdahl en conditions réelles, et c’est l’éditeur de Jira qui le mesure. En 2025, 68 % des développeurs disaient gagner plus de 10 heures par semaine avec l’IA.

8. Plus de code produit, plus de code à relire (0.9 min)

   ![Plus de code produit, plus de code à relire](08-plus-code-produit.webp)

   Ce que mesurent les données. Faros, sur la télémétrie de plus de 10 000 développeurs : les équipes très équipées en IA mergent deux fois plus de pull requests, mais le temps de revue double aussi.

9. Le goulot passe du clavier à la décision et à la revue (0.7 min)

   ![Le goulot passe du code à la décision et à la revue](09-goulot-passe-code.webp)

   Le mécanisme. Avant, le code était souvent l’étape lente.

10. Amdahl donne un plafond optimiste, pas une prévision (0.8 min)

   ![Regard critique : un plafond optimiste](10-regard-critique-plafond.webp)

   Soyons critiques avec le modèle. Un : Amdahl suppose une charge fixe ; on produit plus, c’est Gustafson, et c’est l’effet rebond de Faros.

11. Cinq actions pour livrer vraiment plus vite (0.9 min)

   ![Cinq actions pour livrer plus vite](11-cinq-actions-pour.webp)

   Cinq actions. Un : estimer votre p, c’est votre plafond.

12. Plus rapide, mais sur quelle partie du processus ? (0.6 min)

   ![Plus rapide, mais sur quelle partie du processus ?](12-plus-rapide-mais.webp)

   Lire la règle de Goldratt (reformulée, pas une citation exacte du livre), laisser une seconde. CLIC : la question à poser à chaque promesse d’outil : plus rapide, d’accord, mais sur quelle partie du processus ?

13. Références (appendix)

   ![Références](13-references.webp)

   Annexe, non présentée.

14. Sources vérifiées (1/2) (appendix)

   ![Sources vérifiées (1/2)](14-sources-verifiees-1.webp)

   Annexe, non présentée.

15. Sources vérifiées (2/2) (appendix)

   ![Sources vérifiées (2/2)](15-sources-verifiees-2.webp)

   Annexe, non présentée.

## Sources

Every figure carries its source on its slide; the reference slides at the end list them. Source line of each slide:

| Slide | Source |
| --- | --- |
| Depuis que vous codez avec l’IA, livrez-vous plus vite ? | METR, Becker et al. (2025), Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, arXiv:2507.09089, préprint, 16 devs · METR (2026), We are Changing our Developer Productivity Experiment Design, billet, 57 devs · Atlassian (2026), State of DevEx, éditeur, déclaratif |
| Trois faits que personne ne conteste | Sources : Goldratt, E. M. et Cox, J. (1984), The Goal, North River Press · théorie des contraintes |
| Loi d’Amdahl (n. f., 1967) | D’après Amdahl, G. M. (1967), Validity of the single processor approach to achieving large scale computing capabilities, AFIPS Spring Joint Computer Conference, vol. 30, pp. 483–485 · argument verbal, formule écrite plus tard (Gustafson, 1988) |
| Si le code pèse un tiers, le gain plafonne à 1,5× | Hypothèse p ≈ 1/3 d’après Melvynx (2026), vidéo YouTube · Tidelift (2019), enquête développeurs reprise par Sonar : 32 % du temps à écrire ou améliorer du code, avant les assistants IA |
| Chez Microsoft, le plafond tombe à 1,12× | Microsoft Research (2025), Time Warp: The Gap Between Developers’ Ideal vs Actual Workweeks in an AI-Driven Era, ICSE SEIP 2025, arXiv:2502.15287 · ≈ 11 % de la semaine à coder, déclaratif, 484 devs Microsoft · valeurs à s = 20 |
| L’IA rend du temps. La relecture et l’organisation le reprennent. | Sources : Atlassian (2025, 2026), State of Developer Experience, rapports d’éditeur · 3 500 puis 1 560 répondants, déclaratif · chiffres 2026 lus dans InfoQ, 27 oct. 2026 |
| Plus de code produit, plus de code à relire | Faros AI (2025), The AI Productivity Paradox, rapport d’éditeur, 10 000+ devs, équipes forte vs faible adoption · DORA (2024), Accelerate State of DevOps · DORA (2025), State of AI-assisted Software Development, Google Cloud |
| Le goulot passe du clavier à la décision et à la revue | D’après Goldratt et Cox (1984), The Goal · constat : Faros AI (2025), temps de revue en hausse |
| Amdahl donne un plafond optimiste, pas une prévision | Sources : Gustafson, J. L. (1988), Reevaluating Amdahl’s Law, Communications of the ACM · Faros AI (2025), rapport d’éditeur · DORA (2024, 2025) |
| Cinq actions pour livrer vraiment plus vite | Sources : DORA (2024), indicateurs de livraison logicielle · Value Stream Mapping, cartographie de la chaîne de valeur |
| Plus rapide, mais sur quelle partie du processus ? | D’après Goldratt, E. M. et Cox, J. (1984), The Goal, North River Press (trad., reformulé) |
| Références | Sources : vérifiées le 9 décembre 2026 contre la source primaire, METR revu le 11 décembre |
| Sources vérifiées (1/2) | Sources : fact-check du 9 décembre 2026, METR revu le 11 décembre, détail dans facts.md |
| Sources vérifiées (2/2) | Sources : fact-check du 9 décembre 2026, METR revu le 11 décembre, détail dans facts.md |

## Timing

| Slide | Time |
|---|---|
| 1. Loi d'Amdahl : l'IA nous fait-elle vraiment livrer plus vite ? | 30 s |
| 2. Sondage : livrez-vous plus vite avec l'IA ? (METR 2025 puis fin 2025) | 65 s |
| 3. Trois faits que personne ne conteste | 35 s |
| 4. Loi d'Amdahl : définition | 50 s |
| 5. Calcul : semaine de 35 heures, plafond 1,5× | 45 s |
| 6. Chez Microsoft, le plafond tombe à 1,12× | 50 s |
| 7. L'IA rend du temps, la relecture et l'organisation le reprennent | 40 s |
| 8. Plus de code produit, plus de code à relire | 55 s |
| 9. Le goulot passe du clavier à la décision et à la revue | 40 s |
| 10. Regard critique : un plafond optimiste | 45 s |
| 11. Cinq actions pour livrer vraiment plus vite | 55 s |
| 12. Plus rapide, mais sur quelle partie du processus ? | 35 s |
| **Total** | **≈ 9 min 05 s** |

## Questions to expect

- METR : 19 % plus lents ou 18 % plus rapides ? (2025 contre fin 2025, intervalle qui traverse zéro, borne basse)
- METR mesure des développeurs, pas des équipes : que dit-on de l'équipe ?
- Les modèles de fin 2026 changent-ils ces chiffres de 2024-2025 ?
- Comment mesurer notre propre p sans outil dédié ?
- Faros et Atlassian vendent la solution : peut-on leur faire confiance ?
- Si l'IA accélère aussi la revue, le plafond saute-t-il ?
- Quels indicateurs DORA suivre en premier dans l'équipe ?
- Atlassian compare deux échantillons différents (2025 et 2026) : la chute de 68 % à 26 % est-elle solide ? Ordre de grandeur, déclaratif, éditeur.

## Rendering

`slides.html` holds every slide (fonts from Google Fonts). Opened in a browser, it plays as a presentation: → or Space to advance, ← to go back, F for full screen, `#sN` opens slide N. Each slide renders to a PNG with headless Chrome, then converts to WebP with the pinned ffmpeg of `illustrate-it`:

```bash
for f in [0-9][0-9]-*.webp; do n=${f%.webp}; i=$((10#${f%%-*})); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --user-data-dir="$(mktemp -d)" --screenshot="$PWD/$n.png" "file://$PWD/slides.html#s$i" && mise exec -C ../../../skills/illustrate-it -- ffmpeg -y -i "$PWD/$n.png" -c:v libwebp -quality 90 "$PWD/$f" && rm "$n.png"; done
```

The images here show the last click step of each slide.
