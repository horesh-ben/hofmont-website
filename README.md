# Hofmont website

Static website concept for Hofmont. No build dependencies, tracking, forms, or data collection.

The homepage uses a retouched still frame from the founder's Alpine video (`assets/alpine-hero-clear.webp`, with 800 px and 1200 px versions for smaller screens). The original unretouched crop is kept in `assets/alpine-hero.webp` for reference and is not published. No video or JavaScript is loaded.

Typography is self-hosted: Crimson Text for headings and Source Sans 3 for body text, both under the SIL Open Font License (licences in `assets/fonts/`). Colours follow the brand palette (forest #142C28, champagne #D8C49A, ivory #F3EFE6).

Contact is a plain `mailto:` link to contact@hofmont.ch. The mailbox must exist before the page is shared.

Run `python3 scripts/build.py` to prepare `dist/` for static hosting. The service remains a concept in development, and the page keeps `noindex,nofollow` until a deliberate launch decision.
