# Visual design workshop

Use this exercise to make a design choice, especially when a request says “cleaner”, “more premium” or “more Apple”. These are editorial techniques for applying the guide. Treat them as judgement calls.

## Turn taste into something observable

Before changing a colour or corner, describe the person's next decision. Compare it with the first thing the current surface emphasises. For a new screen, choose representative data, including inconvenient names, empty values and one realistic error. For a supplied image, identify what is actually visible and where. Distinguish a plausible inference from a measured fact.

| Request | Look for | First experiment |
|---|---|---|
| “It feels busy” | Several titles describe the same scope. Containers, badges and fills carry equal weight | Keep the most meaningful heading, group by task and remove one redundant boundary at a time |
| “It feels empty” | A large title or decorative summary displaces the first useful content | Bring the working object forward and add the context required to act on it |
| “It feels generic” | Every feature is a rounded tile with an unrelated symbol | Use the natural shape of the work, such as a contact sheet, timeline, manuscript or table |
| “It feels fragile” | Buttons move during loading, status is ephemeral, layout jumps on input | Reserve space for meaningful feedback, retain the draft and test an interrupted action |
| “It doesn’t feel like a Mac app” | Phone navigation scaled up, missing selection, commands hidden in a single menu | Compare an inspector with a sheet. Try two windows, a keyboard and a pointer |
| “Make it delightful” | Frequent work is repetitive or context is lost after returning | Restore the exact reading position, show a meaningful preview or make an edit easy to reverse |

## Decide on the composition

When the direction is genuinely open, compare two structures using the same content and constraints. Change a consequential relationship, such as whether the list remains visible while editing. Changing only the accent colour rarely answers the question. Evaluate both against the same three criteria.

1. **Comprehension.** Identify the current place, subject and next action without reading the whole screen. Check whether a newcomer can spot the route back.
2. **Efficiency.** Count meaningful interruptions and lost comparisons. A useful confirmation may cost a tap and still be the right choice. A second pane helps only if its information matters now.
3. **Resilience.** Try the longest plausible content and one disruption. What collapses first? Which information must remain? Can the person return to the same item?

Commit to the better composition unless the user asked for alternatives. In an established product, identify the strongest existing screen and reuse its type roles, density, spacing relationships and native behaviour. A local change should feel like part of the same product.

## Work from large relationships to fine details

- **Silhouette.** At reduced size, inspect the large areas of contrast. A camera should be dominated by its viewfinder. A comparison table should expose meaningful rows. If the strongest shape is a background treatment, reduce its prominence or make its purpose clear.
- **Rhythm.** Draw imaginary lines through titles, labels, values and controls. Resolve accidental offsets. Align mixed text sizes on baselines. Give an error a closer relationship to its field than to the next field. Let platform margins set the starting rhythm.
- **Hierarchy.** Give the primary content the contrast and space it deserves. A short status can carry higher importance than a large decorative number. Use a quieter style only for information that really is secondary. Test whether the order still makes sense in greyscale.
- **Meaning.** Pair an ambiguous symbol with a verb. Replace marketing language with the object's real name and the actual consequence. Remove sample data, generic gradients, redundant instructions and decorative cards when they obscure the task. Preserve purposeful branding and genuinely interactive groupings.
- **Depth.** Inspect the boundary between content and the system's controls. Check scrolling behind bars, overlays above photography and rounded shapes inside other rounded shapes. Remove double treatments. A distinctive surface can come from the product's actual imagery, typography or interaction.
- **Time.** Compare first frame, settled frame, press, pending, cancellation and return. A label changing width should not move the next target under a finger. A transition should leave the selected object recognisable when motion is reduced.

## Worked choice for a recording review tool

An audio editor wants to compare takes, mark a good segment and export it. The existing screen opens on three summary cards for minutes recorded, storage and number of files. The selected waveform is below the fold. Export is a tiny icon on each card.

**Direction A** keeps the library central and opens a separate full-window editor. It serves occasional listening well. Comparing four takes requires repeated navigation and rebuilding context.

**Direction B** keeps a selectable list alongside the waveform when space permits. The active take owns the title, transport and time range. Export acts on a labelled selection. Storage becomes prominent only if it could interrupt recording. This direction fits repeated comparison better.

On a Mac, let keyboard selection preview another take without starting playback unexpectedly. Route commands to the active window. In a narrow window, collapse to the selected take and give Back a stable destination. On iPhone, prioritise the waveform, playhead, labelled transport and current range. Offer exact start and end controls for anyone who cannot drag. Preserve the selection in time coordinates during rotation and zoom. Give a person listening with VoiceOver a way to inspect and adjust the range independent of the waveform.

A precise visual adjustment here is to align the elapsed and remaining times with opposite edges of the waveform, use stable-width digits for changing values, and move the labels to a separate line when they compete at larger text sizes. Verify using a 90-minute recording, translated time labels and a near-zero selection. Exported duration, visible range and spoken values should agree.

## Examine the result honestly

Use the same content, window, appearance and locale for a before-and-after comparison. Then vary one condition to locate the failure and combine conditions to challenge the repair. Useful combinations include large text plus a docked keyboard, right-to-left labels plus a narrow pane, and bright imagery plus moving controls.

Where the tools allow, inspect the rendered product itself. Use its accessibility tree to check names, order, roles, values and actions. Use a real interaction sequence to test focus and persistence. Distinguish each kind of evidence. A static image can support a claim about hierarchy. A hit region needs layout or interaction evidence. A custom animation needs time-based observation. A claim about someone’s comfort or understanding benefits from actual user feedback.

Finish when the critical interaction works within the requested scope and the evidence supports the claims. If a material gap remains, identify the exact environment, action and expected result needed to resolve it.
