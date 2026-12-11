# Presentation: Vérifier plus vite que l’IA n’écrit

Date: 2026-12-04 · Length: 20 minutes plus 10 minutes of questions · Audience: Acme developers · Language: French, English subtitles. Presenter: Florian Métoz, Billing team.

Verify faster than the AI writes: why a test only samples while a proof covers every case, what formal methods achieved (seL4, CompCert, HACMS, TLA+ at AWS, the four colour theorem), what they cannot do (Gödel, Turing, Rice), and what the measures say about AI-written code (METR, DORA, Sonar 2026). Hook: Ariane 5 flight 501. Two show-of-hands polls.

## Accessibility

- Text contrast is at least 4.5:1; colour never carries meaning alone, every figure has its words next to it.
- No text is smaller than 24 px on a 1920 × 1080 slide.
- Each slide is a `<section>` with an `aria-label`; speaker notes are in `<aside>`.

## Slides

1. Vérifier plus vite que l’IA n’écrit (0.8 min)

   ![Vérifier plus vite que l’IA n’écrit : validation formelle](01-verifier-plus-vite.webp)

   Bonjour. Je suis Florian Métoz, de l’équipe Billing.

2. Le code était juste. Ses hypothèses ne l’étaient plus. (1.5 min)

   ![Ariane 5 : le code était juste, ses hypothèses ne l’étaient plus](02-ariane-5-code.webp)

   Racontez d’abord l’accident, sans le pourquoi. Vol nominal.

3. Sondage 1 : qu’est-ce qui vous a convaincu que votre code marchait ? (1.3 min)

   ![Sondage 1 : qu’est-ce qui vous a convaincu que votre code marchait ?](03-sondage-1-quest.webp)

   Sondage à main levée, une seule réponse. Lisez la question à voix haute, puis A, B, C, D.

4. Un test échantillonne. Une preuve quantifie. (1.2 min)

   ![Un test échantillonne, une preuve quantifie](04-test-echantillonne-preuve.webp)

   La distinction centrale, en une phrase. Un test qui échoue prouve qu’il y a un bug.

5. La machine vérifie la preuve, pas le programme. (0.8 min)

   ![La machine vérifie la preuve, pas le programme](05-machine-verifie-preuve.webp)

   Quatre temps, rapides. Un : un humain écrit l’énoncé, en logique.

6. Deux théorèmes célèbres, deux preuves vérifiées par machine (0.6 min)

   ![Deux théorèmes célèbres, deux preuves vérifiées par machine](06-deux-theoremes-celebres.webp)

   Deux exemples, vite. Les quatre couleurs : un milliard de cas vérifiés par programme en 1976, puis la preuve entière refaite en Coq en 2005, environ 60 000 lignes vérifiées par la machine.

7. 8 700 lignes de code. 200 000 lignes de preuve. (1.2 min)

   ![seL4, CompCert, HACMS : trois preuves de logiciel](07-sel4-compcert-hacms.webp)

   Trois cas, trois leçons. seL4 : un micro-noyau de 8 700 lignes de C, 600 lignes d’assembleur.

8. Un bug dont la plus courte trace d’erreur fait 35 étapes (1.2 min)

   ![TLA+ chez AWS : un bug dont la plus courte trace fait 35 étapes](08-tla-chez-aws.webp)

   Le monde des systèmes distribués, où le test est encore plus faible : les bugs demandent des séquences d’événements improbables. AWS utilise TLA+, un langage où l’on décrit un protocole pour en explorer tous les états, depuis 2011 : 10 systèmes, 7 équipes au moment de l’article.

9. 10³⁰ tarifs possibles : on vérifie la forme, pas les cas (1.1 min)

   ![Billing, moteur de tarification : 10³⁰ tarifs possibles, on vérifie la forme du calcul, pas les cas](09-billing-moteur-tarification.webp)

   Et chez nous ? Fin 2023, on construit le moteur de tarification.

10. Ce qu’une preuve achète, et ce qu’elle laisse dehors (1.1 min)

   ![Ce qu’une preuve achète, et ce qu’elle laisse dehors](10-ce-quune-preuve.webp)

   Le bilan. À gauche, ce qu’on achète.

11. MCAS a fait exactement ce qu’on lui avait demandé. (1.2 min)

   ![737 MAX : MCAS a fait exactement ce qu’on lui avait demandé](11-737-max-mcas.webp)

   Le cas le plus important du talk, parce qu’il invalide une croyance répandue : « si on prouve, on est tranquille ». MCAS, sur le 737 MAX : l’acronyme anglais d’un système d’augmentation de la manœuvre, un automatisme qui corrigeait l’inclinaison de l’avion pour qu’il se comporte comme un 737 plus ancien.

12. Aucun outil ne décidera la vérité à votre place. (0.9 min)

   ![Gödel, Turing, Rice : pourquoi aucun outil ne décide la vérité](12-godel-turing-rice.webp)

   Trois résultats, en une minute, sans les démontrer. Gödel, 1931 : tout système cohérent assez riche pour faire de l’arithmétique contient des énoncés vrais qu’il ne peut pas prouver.

13. Une preuve est un contrat. La probabilité est sa prime. (1.1 min)

   ![SIL et probabilité de défaillance à la demande](13-sil-probabilite-defaillance.webp)

   Le pont avec l’assurance. Une preuve répond à « est-ce que c’est vrai, pour toutes les entrées ?

14. 19 juillet 2024 : une mise à jour, 8,5 millions de machines (0.9 min)

   ![CrowdStrike, 19 juillet 2024 : la validation qui manquait](14-crowdstrike-19-juillet.webp)

   Pour le public assurance, un cas de 2024. Le 19 juillet, une mise à jour de contenu de CrowdStrike fait planter 8,5 millions de machines Windows.

15. Aux Olympiades 2024, l’IA décroche l’argent. Chaque preuve est vérifiée par un noyau. (1.2 min)

   ![AlphaProof et les Olympiades 2024 : l’IA qui prouve](15-alphaproof-olympiades-2024.webp)

   Maintenant l’IA, côté pile. Juillet 2024 : AlphaProof et AlphaGeometry 2 obtiennent 28 points sur 42 aux Olympiades internationales de mathématiques, soit une médaille d’argent — le seuil de l’or était à 29.

16. L’IA écrit le code plus vite qu’on ne le vérifie. (1.1 min)

   ![METR et DORA : l’IA écrit plus vite qu’on ne vérifie](16-metr-dora-lia.webp)

   Côté écriture, l’IA accélère, et je corrige au passage un chiffre qui a beaucoup circulé. METR, un institut de recherche indépendant, mesure en essai contrôlé le temps que mettent des développeurs open source expérimentés sur leurs vraies tâches.

17. Cinq choses à changer, dès lundi (1.2 min)

   ![Cinq choses à changer dès lundi](17-cinq-choses-changer.webp)

   Cinq actions. Un : écrire la propriété avant le code.

18. Sondage 2 : lundi, qu’est-ce que vous changez ? (0.9 min)

   ![Sondage 2 : lundi, qu’est-ce que vous changez ?](18-sondage-2-lundi.webp)

   Deuxième et dernier sondage, l’engagement. Mains levées, une réponse.

19. Ariane 5 n’a pas manqué de tests.Elle a manqué d’une preuve. (0.7 min)

   ![Ariane 5 n’a pas manqué de tests, elle a manqué d’une preuve](19-ariane-5-na.webp)

   La phrase à retenir, et elle est double. Ariane 5 n’a pas manqué de tests : des milliers de corrections, des revues, des simulations.

20. Ce que le talk affirme, et qui le dit (appendix)

   ![Sources : ce que le talk affirme et qui le dit, revues à gauche, industrie et enquêtes à droite](20-sources-ce-talk.webp)

   Une seule slide de récapitulatif, à laisser affichée : une ligne = une affirmation du talk et sa référence. Les publications évaluées par les pairs sont à gauche, l’industrie et les rapports d’enquête à droite — la séparation est le message : Parametrix, Fitch et DORA publient leurs propres chiffres.

21. Les mots du talk : définitions, abréviations (appendix)

   ![Lexique : définitions des mots du talk et abréviations employées](21-lexique-definitions-mots.webp)

   À ne pas projeter avant la fin : le lexique est là pour les questions, il ne se commente pas. Définitions à gauche, abréviations à droite — c’est la page où l’on renvoie.

## Sources

Every figure carries its source on its slide; the reference slides at the end list them. Source line of each slide:

| Slide | Source |
| --- | --- |
| Vérifier plus vite que l’IA n’écrit | ESA/CNES, Ariane 501 Inquiry Board Report (J.-L. Lions, dir.), 19 juillet 1996 · pertes supérieures à 370 M$ : Dowson (1997), ACM SIGSOFT Software Engineering Notes 22(2) |
| Le code était juste. Ses hypothèses ne l’étaient plus. | Ariane 501 Inquiry Board Report (1996) · les deux calculateurs inertiels (SRI), logiciels identiques, sont tombés à 70 ms d’intervalle : la redondance couvrait le matériel, pas le logiciel |
| Un test échantillonne. Une preuve quantifie. | Dijkstra (1969), Notes on Structured Programming, EWD249, § 3, corollaire (trad.) · l’exemple du multiplicateur 27 bits ouvre le même paragraphe |
| La machine vérifie la preuve, pas le programme. | Curry–Howard : une proposition est un type, une preuve est un programme de ce type · Coq, Isabelle, Lean sont des vérificateurs, pas des démonstrateurs |
| Deux théorèmes célèbres, deux preuves vérifiées par machine | Gonthier (2008), « Formal Proof — The Four Color Theorem », Notices of the AMS · Gonthier et al. (2013), « A Machine-Checked Proof of the Odd Order Theorem », ITP, Springer |
| 8 700 lignes de code. 200 000 lignes de preuve. | Klein et al. (2010), « seL4: Formal Verification of an OS Kernel », CACM · Yang et al. (2011), « Finding and Understanding Bugs in C Compilers », PLDI · Fisher, Launchbury & Richards (2017), Phil. Trans. R. Soc. A · DARPA, HACMS |
| Un bug dont la plus courte trace d’erreur fait 35 étapes | Newcombe, Rath, Zhang, Munteanu, Brooker, Deardeuff (2015), « How Amazon Web Services Uses Formal Methods », CACM 58(4) · en service depuis 2011 : 10 systèmes, 7 équipes |
| 10³⁰ tarifs possibles : on vérifie la forme, pas les cas | Observation terrain, dépôt BillingApi : référentiel auto (janv. 2024, 28 facteurs) · 405 cas de test du moteur · Acme.Billing.Script.Runner, FsCheck 3.0 (févr. 2024) · Planck Collaboration (2020), A&A 641 |
| Ce qu’une preuve achète, et ce qu’elle laisse dehors | Klein et al. (2010) · Leroy (2009), « Formal Verification of a Realistic Compiler », CACM · la base de confiance de seL4 est publiée telle quelle par ses auteurs |
| MCAS a fait exactement ce qu’on lui avait demandé. | KNKT (2019), Lion Air 610 final report · JATR (2019) · NTSB (2019), safety recommendations · US DOJ, deferred prosecution agreement, janvier 2021 |
| Une preuve est un contrat. La probabilité est sa prime. | IEC 61508-1:2010, tableau 2 (mode à faible demande) · le SIL ne s’obtient pas avec un seul chiffre : il faut aussi l’architecture matérielle et la maîtrise des défaillances systématiques |
| 19 juillet 2024 : une mise à jour, 8,5 millions de machines | Parametrix (24 juillet 2024), estimation d’assureur · Microsoft (2024), 8,5 millions d’appareils · Fitch (2024) : pertes assurées mondiales estimées entre 5 et 9 Md$ |
| Aux Olympiades 2024, l’IA décroche l’argent. Chaque preuve est vérifiée par un noyau. | DeepMind (2024), « AI achieves silver-medal standard solving IMO problems » · Hubert et al. (2025), Nature 651:607 · Tao et al. (2025), Equational Theories Project, arXiv 2512.07087 |
| L’IA écrit le code plus vite qu’on ne le vérifie. | METR (fév. 2026), billet « We are Changing our Developer Productivity Experiment Design », 57 développeurs · Becker et al. (2025), arXiv 2507.09089 · DORA (2024, 2025) · Sonar (nov. 2026), State of Code 2027, 1 026 répondants · rapports d’industrie |
| Cinq choses à changer, dès lundi | D’après les pratiques décrites par Klein et al. (2010), Leroy (2009) et Newcombe et al. (2015) · le point 05 relève de notre expérience, pas d’une mesure |

## Timing

| Slide | Time |
|---|---|
| 1. Vérifier plus vite que l’IA n’écrit : validation formelle | 45 s |
| 2. Ariane 5 : le code était juste, ses hypothèses ne l’étaient plus | 90 s |
| 3. Sondage 1 : qu’est-ce qui vous a convaincu que votre code marchait ? | 80 s |
| 4. Un test échantillonne, une preuve quantifie | 75 s |
| 5. La machine vérifie la preuve, pas le programme | 50 s |
| 6. Deux théorèmes célèbres, deux preuves vérifiées par machine | 35 s |
| 7. seL4, CompCert, HACMS : trois preuves de logiciel | 75 s |
| 8. TLA+ chez AWS : un bug dont la plus courte trace fait 35 étapes | 70 s |
| 9. Billing, moteur de tarification : 10³⁰ tarifs possibles, on vérifie la forme du calcul, pas les cas | 65 s |
| 10. Ce qu’une preuve achète, et ce qu’elle laisse dehors | 65 s |
| 11. 737 MAX : MCAS a fait exactement ce qu’on lui avait demandé | 70 s |
| 12. Gödel, Turing, Rice : pourquoi aucun outil ne décide la vérité | 55 s |
| 13. SIL et probabilité de défaillance à la demande | 65 s |
| 14. CrowdStrike, 19 juillet 2024 : la validation qui manquait | 55 s |
| 15. AlphaProof et les Olympiades 2024 : l’IA qui prouve | 70 s |
| 16. METR et DORA : l’IA écrit plus vite qu’on ne vérifie | 65 s |
| 17. Cinq choses à changer dès lundi | 70 s |
| 18. Sondage 2 : lundi, qu’est-ce que vous changez ? | 55 s |
| 19. Ariane 5 n’a pas manqué de tests, elle a manqué d’une preuve | 40 s |
| **Total** | **19 min 55 s** |
| Questions | ≈ 10 min |

## Questions to expect

Créneau TechTalk de 30 min : 20 min de talk, puis 10 min de questions, avec la slide des sources et le lexique affichés.

Questions à prévoir :

- Le moteur de tarification est-il vraiment « prouvé » ? Non : un argument de structure (produit de coefficients) écrit en tests, plus 4 × 20 000 requêtes FsCheck comparées entre l’ancien et le nouveau moteur.
- Que se passe-t-il si un coefficient de la grille actuarielle est faux ? Les deux moteurs le calculent fidèlement : la spécification reste hors de la vérification.
- FsCheck, c’est quoi ? Une bibliothèque .NET de tests par propriétés : on énonce « pour toute entrée », elle génère les entrées et réduit un contre-exemple.
- Combien coûte une preuve comparée à des tests (seL4 : 25 années-personnes) ?
- L’IA peut-elle écrire les preuves à notre place (AlphaProof, Lean) ?
- L’IA ralentit-elle les développeurs de 19 % ? C’était METR début 2025. Avec les outils de fin 2025 : −18 % de temps en moyenne (IC −38 % à +9 %, borne basse), mesuré par développeur, pas par équipe.
- Sonar vend des outils de vérification : peut-on croire ses 76 % ? C’est déclaratif et intéressé ; c’est cohérent avec METR (gain d’écriture) et DORA (stabilité en baisse), et c’est dit sur la slide.

## Rendering

`slides.html` holds every slide (fonts from Google Fonts). Opened in a browser, it plays as a presentation: → or Space to advance, ← to go back, F for full screen, `#sN` opens slide N. Each slide renders to a PNG with headless Chrome, then converts to WebP with the pinned ffmpeg of `illustrate-it`:

```bash
for f in [0-9][0-9]-*.webp; do n=${f%.webp}; i=$((10#${f%%-*})); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --user-data-dir="$(mktemp -d)" --screenshot="$PWD/$n.png" "file://$PWD/slides.html#s$i" && mise exec -C ../../../skills/illustrate-it -- ffmpeg -y -i "$PWD/$n.png" -c:v libwebp -quality 90 "$PWD/$f" && rm "$n.png"; done
```

The images here show the last click step of each slide.
