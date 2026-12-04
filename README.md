# chevrashas.ca

Website of Chevra Shas of Toronto, 3545 Bathurst Street.

- `public/` is the site that gets published: `index.html`, `logo.png` and the pictures in `img/`. There is no build step.
- `src/` holds the page template and the script that assembled `public/index.html` from it. They are kept for reference; day-to-day changes are made directly in `public/index.html`.

Cloudflare Pages settings: no build command, build output directory `public`.
