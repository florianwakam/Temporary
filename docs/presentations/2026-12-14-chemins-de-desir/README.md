# Presentation: Le chemin qui n'était sur aucun plan

Date: 2026-12-14 · Length: 10 minutes (lightning talk) · Audience: Acme developers · Language: French. Presenter: Florian METOZ, Billing team.

Desire paths: the trail people wear across the lawn where the plan said to turn at a right angle. Virginia Tech paved what students walked, twenty passages are enough to draw a path, Detroit shows 5,680 of them from the sky. Software has its desire paths too: workarounds, shadow tools, unused features. Pave them or erase them, and five actions for Monday.

## Accessibility

- Text contrast is at least 4.5:1; colour never carries meaning alone, every figure has its words next to it.
- No text is smaller than 24 px on a 1920 × 1080 slide.
- Each slide is a `<section>` with an `aria-label`; speaker notes are in `<aside>`.

## Slides

1. Le chemin qui n'était sur aucun plan (0.3 min)

   ![Le chemin qui n'était sur aucun plan](01-le-chemin-qui-n.webp)

   Bonjour. Vous avez tous déjà coupé par la pelouse.

2. Les étudiants ont tracé, l'université a goudronné (0.7 min)

   ![Virginia Tech : les étudiants ont tracé, l'université a goudronné](02-virginia-tech-les-etudiants.webp)

   Une histoire vraie, à Virginia Tech. Au centre du campus, une immense pelouse, le Drillfield.

3. Le plan tourne à angle droit, les gens vont tout droit (0.7 min)

   ![Un chemin de désir, c'est le trajet que les gens veulent faire](03-un-chemin-de-desir.webp)

   D'où vient le mot ? Des ingénieurs du trafic.

4. Personne ne le dessine. Il émerge, puis il s'auto-entretient. (0.9 min)

   ![Le mécanisme : un compromis auto-organisé](04-le-mecanisme-un-compromis.webp)

   Helbing, physicien, l'a modélisé dans Nature en 1997. Trois règles : chaque pas écrase l'herbe, une trace visible attire les marcheurs suivants, l'herbe repousse si personne ne passe.

5. Combien de passages pour détruire la moitié d'un tapis de fougères ? (0.9 min)

   ![20 passages suffisent](05-20-passages-suffisent.webp)

   Petit sondage : combien de passages pour détruire la moitié d'un tapis de fougères ? Cent ?

6. Detroit : des sentiers sur les terrains vides, visibles depuis le ciel (0.8 min)

   ![Detroit : 5 680 sentiers visibles du ciel](06-detroit-5-680-sentiers.webp)

   À Detroit, avec les terrains vides, les chercheurs ont compté plus de cinq mille sentiers sur les images aériennes, environ 250 kilomètres. Des raccourcis à travers les parcelles vers l'école, le bus, le magasin.

7. Trois prémisses pour le logiciel (0.8 min)

   ![Trois prémisses](07-trois-premisses.webp)

   Trois prémisses. Un : on est mauvais pour deviner.

8. Le logiciel a ses chemins de désir… et on les a goudronnés (0.9 min)

   ![Le logiciel a ses chemins de désir](08-le-logiciel-a-ses.webp)

   Côté logiciel, les exemples sont célèbres. Le hashtag : un utilisateur, Chris Messina, le propose en 2007.

9. Du gazon au lean : quatre gestes, une boucle (1.0 min)

   ![Du gazon au lean : la même boucle](09-du-gazon-au-lean.webp)

   Le parallèle tient en quatre gestes, en boucle. Laisser marcher : on livre petit ; DORA dit qu'un lot de plus d'une semaine est déjà trop gros.

10. Tout chemin n'est pas bon à goudronner (0.9 min)

   ![Goudronner ou effacer](10-goudronner-ou-effacer.webp)

   Attention au contresens. La même image sert deux thèses opposées.

11. Cinq gestes pour suivre les pas (0.9 min)

   ![Cinq gestes pour lundi](11-cinq-gestes-pour-lundi.webp)

   Concrètement, pour lundi. Un : livrer petit, ne pas paver tout le campus avant que quiconque y marche.

12. Le chemin qui n'était sur aucun plan est souvent le bon. Regardez où l'on marche avant de goudronner. (0.5 min)

   ![Regardez où l'on marche avant de goudronner](12-regardez-ou-l-on.webp)

   Gall le résume : ce qui marche en grand a d'abord marché en petit. [clic] Le chemin qui n'était sur aucun plan est souvent le bon.

13. Références (appendix)

   ![Références](13-references.webp)

14. Sources vérifiées le 14 décembre 2026 (appendix)

   ![Sources 1 / 4](14-sources-1-4.webp)

15. Sources vérifiées le 14 décembre 2026 (appendix)

   ![Sources 2 / 4](15-sources-2-4.webp)

16. Sources vérifiées le 14 décembre 2026 (appendix)

   ![Sources 3 / 4](16-sources-3-4.webp)

17. Photographies (appendix)

   ![Sources 4 / 4](17-sources-4-4.webp)

## Questions to expect

- Comment distinguer un chemin de désir utile d'un contournement d'un processus cassé ?
- Quelles traces d'usage avons-nous aujourd'hui sur nos API (Datadog, logs) ?
- Supprimer une feature peu utilisée : comment éviter de casser un client qui en dépend (loi de Hyrum) ?
- La paved road doit-elle être obligatoire ?
- Le chiffre de 80 % de features inutilisées est-il fiable ?
- L'histoire de l'université qui attend un an avant de goudronner est-elle vraie ?

## Rendering

`slides.html` holds every slide (fonts from Google Fonts); `2026-12-14-chemins-de-desir.pdf` is the static export, one page per slide, links clickable. Each slide renders to a PNG with headless Chrome, then converts to WebP with the pinned ffmpeg of `illustrate-it`:

```bash
for f in [0-9][0-9]-*.webp; do n=${f%.webp}; i=$((10#${f%%-*})); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --user-data-dir="$(mktemp -d)" --screenshot="$PWD/$n.png" "file://$PWD/slides.html#s$i" && mise exec -C ../../../skills/illustrate-it -- ffmpeg -y -i "$PWD/$n.png" -c:v libwebp -quality 90 "$PWD/$f" && rm "$n.png"; done
```

The images here show the last click step of each slide.
