# Strategy — Draw the Cutest Puppy

## Goal
Win the AI judge's pairwise "cuter at first glance" comparison. The
judge weighs, in order: (1) cuteness at first glance, (2) craft —
composition, colour and detail, (3) originality, (4) fit to the theme.

## Approach
- **Maximum aww in the first glance:** a front-facing puppy with an
  oversized head (baby-schema proportions), huge glossy eyes with big
  catchlights, a pink tongue sticking out, and blushing cheeks. The
  face fills the centre of the frame — no searching needed to find the
  puppy.
- **Craft:** warm, harmonious palette (golden fur, chocolate ears, red
  bandana, cream background); soft outlines; layered details (inner
  ears, fur tufts, toe beans, polka-dot bandana, wagging tail, hearts
  and paw prints); drawn at 2x supersampling and downscaled for smooth
  edges.
- **Originality:** a polished vector-style illustration with a
  characterful pose and accessories, not a generic flat doodle — the
  bandana, tongue and tail give it a distinct personality.
- **Fit:** one puppy, drawn entirely with code (Pillow shapes only),
  filling the frame; nothing in the image competes with the puppy.

## Risks
- The judge compares against other entries pairwise; a very strong
  realistic or watercolour-style entry could beat a cartoon style.
  Mitigation: the cartoon style is deliberately high-charm (big eyes,
  tongue out, blush) which reads instantly at thumbnail size.
- No text in the image: the brief says cuteness should be shown, not
  explained, so no caption or label was added.
