# Cosmo signature

Gabriel's sign-off for the things he builds: two little pixel-art Cosmos hop together and high-five over "You've made it to the end". Footnote-size (57×30), plays once each time it comes into view.

Live: https://gabrielfjrfi.github.io/cosmo-signature/

## Use it on a page

Paste [`snippet.html`](snippet.html) at the very end of the page, before any footer. The snippet holds the text,
the styling and the replay, plus an inline copy of the GIF, which it can play straight away (no broken-image
flash while loading). It also fetches the current `https://gabrielfjrfi.github.io/cosmo-signature/cosmo-signature.gif`;
once that has loaded and checks out as a GIF under 200 KB, the next plays use it. If the fetch fails, the inline
copy keeps playing.

Only an image is fetched, never code, so nothing from this site runs on the pages that use it. Pages with a strict
content security policy (Claude artifacts, for one) block the fetch and always show the inline copy.

## Change it

- The drawing and animation: edit `scripts/cosmo_signature.py`, run `python3 scripts/cosmo_signature.py`
  (needs Pillow), push to `main`. Every page shows the new GIF within about 10 minutes (GitHub Pages cache).
- The text, size or behaviour live in each page's snippet, on purpose: change `snippet.template.html`, rerun,
  and re-paste the snippet where it should change.

## Files

| File | What |
|---|---|
| `cosmo-signature.gif` | The animation, 114×60 (2× for sharp screens), transparent, plays once |
| `cosmo-signature.svg`, `.png` | Still of the last frame |
| `snippet.html` | What pages paste in (generated) |
| `index.html` | The demo page with a Copy button (generated) |
