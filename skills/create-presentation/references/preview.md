# Preview a Slides deck

Render every slide locally with headless Chrome, then look at them four per image.

1. Build one HTML file per slide in a scratch folder: the Google Fonts links from `deck.json` `faces`, a base style (`body{zoom:.5;overflow:hidden}`, `body>section{width:1920px;height:1080px;overflow:hidden;box-sizing:border-box;position:relative}`, `aside{display:none}`), then `deck.css`, then `*{animation:none!important}.fragment{opacity:1!important;transform:none!important}` so the final state shows, then the slide's `<section>`.
2. Screenshot each file:

   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
     --window-size=960,540 --virtual-time-budget=4000 --screenshot=s01.png file://$PWD/s01.html
   ```

3. Tile four PNGs in a 2×2 HTML grid (`<img width=960 height=540>`), screenshot it at `--window-size=1926,1086`, and read the tiles.
4. `x-icon` and `x-shape` render as plain squares here; that is expected. Treat text overflow, clipped content and empty half-slides as real.
