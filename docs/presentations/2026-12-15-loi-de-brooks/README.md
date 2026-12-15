# Presentation: Moins nombreux, plus rapides : ce que Brooks dit aux équipes et aux agents

Date: 2026-12-15 · Length: 10 minutes · Audience: Acme developers · Language: French. Presenter: Florian METOZ, Billing team.

Brooks's law (1975) — adding people to a late software project makes it later — checked against 2025–2026 measures with AI agents: the OS/360 "150 versus 10" story, Brooks's four curves, n(n−1)/2 links, ISBSG and Staats on team size, Ringelmann's rope next to Cursor's twenty agents, a developer slower with AI, sixteen agents on one bug, and when several agents help (+81 %) or hurt (−50 %). Five actions, one show-of-hands poll.

## Accessibility

- Text contrast is at least 4.5:1; colour never carries meaning alone, every figure has its words next to it.
- No text is smaller than 24 px on a 1920 × 1080 slide.
- Each slide is a `<section>` with an `aria-label`; speaker notes are in `<aside>`.

## Slides

1. Moins nombreux, plus rapides : ce que Brooks dit aux équipes et aux agents (0.3 min)

   ![Moins nombreux, plus rapides : ce que Brooks dit aux équipes et aux agents](01-moins-nombreux-plus-rapides.webp)

   Se présenter. Écran : le titre seul.

2. 10 architectes en retard, ou 150 développeurs qui attendent ? (0.9 min)

   ![150 contre 10 : l'erreur que Brooks s'attribue](02-150-contre-10-l.webp)

   Une histoire vraie, racontée par Brooks lui-même. Années 1960, IBM construit OS/360, le système d’exploitation de ses nouveaux ordinateurs : plus de mille personnes au pic.

3. Votre projet a deux mois de retard. Vous faites quoi ? (0.6 min)

   ![Sondage : projet en retard, que faites-vous ?](03-sondage-projet-en-retard.webp)

   Je lis les trois options, levez la main. Compter à voix haute.

4. Trois faits que personne ne conteste (0.8 min)

   ![Trois faits que personne ne conteste](04-trois-faits-que-personne.webp)

   Avant d’argumenter, trois faits. Un : un nouveau doit apprendre ; dans une étude Microsoft de 2021, un manager attend six mois avant qu’un nouveau soit autonome.

5. Le délai selon le nombre de personnes (0.8 min)

   ![Quatre courbes : ajouter des personnes ne raccourcit pas toujours le délai](05-quatre-courbes-ajouter-des.webp)

   Les quatre courbes de Brooks, redessinées. En abscisse les personnes, en ordonnée les mois.

6. Les liens grandissent plus vite que l’équipe (0.6 min)

   ![Les liens à coordonner croissent comme n(n−1)/2](06-les-liens-a-coordonner.webp)

   Pourquoi la courbe remonte : la communication. Chaque paire est un lien à entretenir.

7. Par point de fonction livré, deux fois plus d’heures à 9 (0.9 min)

   ![Moins nombreux, plus rapides : deux fois moins d'heures par point de fonction](07-moins-nombreux-plus-rapides.webp)

   Le chiffre clé du titre. L’ISBSG, une base internationale de projets logiciels : 584 projets dont on connaît la taille d’équipe.

8. Un siècle d’écart, la même courbe (0.8 min)

   ![Un siècle d'écart, la même courbe : la corde et les agents](08-un-siecle-d-ecart.webp)

   Max Ringelmann, ingénieur agronome français, fait tirer des hommes sur une corde dans les années 1880 ; il publie en 1913. Seul : 100 %.

9. Face, avec l’IA. Pile, sans. (1.0 min)

   ![Un renfort IA qui ralentit : pile ou face pendant six semaines](09-un-renfort-ia-qui.webp)

   Le parallèle avec l’IA, par une histoire. Mike Judge, vingt-cinq ans de métier, adopteur de la première heure des assistants de code.

10. Seize agents, un seul bug (0.8 min)

   ![Seize agents, un seul bug : les agents subissent aussi la loi de Brooks](10-seize-agents-un-seul.webp)

   Et entre agents, sans humain ? Février 2026, Anthropic fait écrire un compilateur C par seize agents en parallèle.

11. Plusieurs agents : +81 % ou −50 %, selon la tâche (0.7 min)

   ![Plusieurs agents aident sur une tâche découpable, nuisent sur une tâche séquentielle](11-plusieurs-agents-aident-sur.webp)

   Une étude de Google et du MIT, 260 configurations testées. Même architecture : un agent chef qui distribue à des agents exécutants.

12. Cinq actions pour aller plus vite à moins nombreux (1.0 min)

   ![Cinq actions pour aller plus vite à moins nombreux](12-cinq-actions-pour-aller.webp)

   Cinq actions. Un : couper avant d’ajouter ; un projet en retard se rattrape en réduisant le périmètre, le renfort sert en début de projet.

13. Moins nombreux, plus rapides : conclusion (0.5 min)

   ![Moins nombreux, plus rapides : conclusion](13-moins-nombreux-plus-rapides.webp)

   Lire la phrase de Brooks, laisser une seconde. En 2013, quand Washington a annoncé un renfort massif pour sauver le site Healthcare.gov, Brooks, 82 ans, a ressorti cette image dans un journal de Caroline du Nord.

14. Références (appendix)

   ![Références](14-references.webp)

## Questions to expect

- Le renfort ne marche-t-il jamais ? En début de projet, sur des tâches découpables, si ; McConnell (1999) conteste même la loi pour les projets mal suivis.
- Les études IA ne sont-elles pas déjà périmées avec les modèles de 2026 ? METR 2026 trouve plutôt un gain, mais un signal qu’il juge peu fiable.
- Un agent compte-t-il vraiment comme une personne dans n(n−1)/2 ?
- Quelle taille d’équipe viser chez nous ?
- Comment découper une tâche pour plusieurs agents sans conflits de merge ?

## Rendering

`slides.html` holds every slide (fonts from Google Fonts); `2026-12-15-loi-de-brooks.pdf` is the static export, one page per slide, links clickable. Each slide renders to a PNG with headless Chrome, then converts to WebP with the pinned ffmpeg of `illustrate-it`:

```bash
for f in [0-9][0-9]-*.webp; do n=${f%.webp}; i=$((10#${f%%-*})); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --user-data-dir="$(mktemp -d)" --screenshot="$PWD/$n.png" "file://$PWD/slides.html#s$i" && mise exec -C ../../../skills/illustrate-it -- ffmpeg -y -i "$PWD/$n.png" -c:v libwebp -quality 90 "$PWD/$f" && rm "$n.png"; done
```

The images here show the last click step of each slide.
