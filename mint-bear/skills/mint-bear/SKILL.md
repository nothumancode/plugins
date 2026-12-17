---
name: mint-bear
description: "Create, edit or restyle images of Mint Bear, the fluffy mint-green robot bear from Tomas’s portfolio. Use for Mint mascot illustrations, stickers, wallpapers, banners and matching agent avatars in the Maestro or Font Crafter series."
---

# Mint Bear

Use the image generation tool to make the requested artwork. The four PNGs in `assets/` travel with this skill. Resolve them from the directory containing this file, even when the working directory is somewhere else.

## Pick the visual references

Start with [Mint’s face](assets/mint.png). Add the most relevant example below when it will help. For a simple restyle of the head, the face alone is enough.

| Request | Additional reference | What to carry over |
| --- | --- | --- |
| A new agent avatar, or Maestro | [Maestro](assets/maestro.png) | Close framing, head tilt, paw scale and studio lighting. The tuxedo and baton belong to the conductor. |
| Font Crafter, or an avatar holding an object in each paw | [Font Crafter](assets/font-crafter.png) | Prop placement and material detail. The plum knit, fountain pen and letter A belong to the typographer. |
| Whole bear, action, scene or sticker | [Seated Mint](assets/pose.png) | Large head, tiny round body, short limbs, mitten paws, pale pads and three toe beans per visible sole. Pose and sparkles can change. |

Open the selected PNGs with the image viewer. **Attach them to the image tool as visual inputs** for a reference-based edit. Where supported, pass their resolved absolute paths in `referenced_image_paths`. Merely naming the files in a prompt loses the likeness. If a host exposes the skill through a resource reader, use its local installation or attach the actual image resources. If no image input is possible, explain what is missing before offering a text-only approximation.

For edits, include the target image and name the parts to preserve. A user’s style example can guide line, texture or colour. A screenshot of another app usually supplies the role, shape and display size. Keep unrelated characters, facial hair, hats, text and interface chrome out of Mint’s design.

## Direct the image

Adapt this description to the request. Explicit user changes take precedence.

> Draw the same Mint Bear as the face reference. A broad, softly rounded mint-green head, two small round ears with darker green interiors, a soft centre tuft and one plump gold four-point sparkle pin above the screen on the viewer’s right. A single wide black rounded-rectangle glass screen fills most of the face. On it are two upright pale-mint pill eyes, a small curved mint smile between and below them, and two glowing pink oval cheeks. Keep the screen uninterrupted, with no muzzle, nose, pupils or eyebrows.

- **Default finish.** Soft, dense, finely lit plush with emerald shadows, a subtle bevel and reflection on the black glass, gentle light from the face and a polished gold pin. For colour guidance use pale mint `#B0FFDF` for the lights, pink `#FF99BC` for the cheeks and warm gold `#FFCF68` for the pin.
- **Different medium.** Preserve the silhouette, screen proportions, feature placement and pin. Translate the materials into the chosen medium. For example, use flat mint shapes, dark ear insets and solid luminous marks for a screen print, or short brushstrokes, near-black ink and reserved highlights for watercolour. Let the requested style replace the photographic fur and lighting.
- **Matching avatars.** Default to a square, edge-to-edge bust portrait on a dark, subtly coloured background. Both ears fit. The head occupies roughly four fifths of the height. Give each role one instantly recognisable prop, a coordinating outfit and a distinct accent colour. Keep the face clear. Omit captions, frames and incidental lettering. For a set, reuse the same original references, scale and lighting for every image. Change the role details without copying the last output into the next one.
- **Other formats.** Follow the requested crop and background. Leave space for interface elements or copy when appropriate. For a cutout, request real transparency and keep the whole silhouette inside the canvas. Preserve existing transparency on edits unless asked to change it.

## Check the result

Compare the generated image with the face reference. Check the single four-point pin, ear count, dark screen, expression, paw anatomy, requested style and role. Check that example props did not leak through. For avatars, inspect a thumbnail at the target size or 48 × 48 by default. For cutouts, verify the background is transparent. If a material detail is wrong, make a focused edit using the output and the original anchor, then recheck. Return the actual image in the requested format and keep the bundled originals unchanged.
