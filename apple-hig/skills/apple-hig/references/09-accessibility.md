# 09 Accessibility is part of the interaction

A field researcher loses mobile reception while a photo is uploading. A warning triangle appears beside the observation. Can someone who cannot see the triangle tell whether the note itself was saved, identify which photo failed and retry that upload? This question tests the design, the state model and the accessibility implementation at once.

### Design the sequence someone will hear

Start with the [VoiceOver guidance](https://developer.apple.com/design/human-interface-guidelines/voiceover). Work through the accessibility tree in the order someone encounters it. Every stop should answer a question or offer an action. A title identifies the destination. Section headings support navigation with the rotor. A row communicates the information needed to decide whether to open it. A separate control earns its place if it has an independent purpose.

In Field Notes, an observation with one failed attachment could expose these elements. The wording describes the information available. VoiceOver controls the final phrasing and order according to language and verbosity.

| Element | Accessible name | Value or state | Behaviour |
|---|---|---|---|
| Observation link | Heron at East Pool | Saved on this device. One photo failed to upload. | Opens this observation |
| Photo in the detail view | Grey heron beside a reed bed | Upload failed | Opens a preview |
| Retry button | Retry upload | Unavailable during retry | Retries only the failed attachment |
| Progress indicator during retry | Uploading photo | Percentage when measured | Reports progress on inspection |

The photo description assumes a real caption or a verified description. With no description, identify the attachment using available facts such as its position and capture time. Avoid inventing what it depicts. Hide a decorative thumbnail that simply repeats the link’s content. A visible Retry button and a custom action that does exactly the same thing can create duplicate work for the listener. Inspect the result before adding both.

**Keep the name stable while the value changes.** Use a short label for identity, a native role for behaviour, a value for changing information and a hint only for a consequence that remains unclear. Including “button” in a label often repeats what the system already says. A test identifier such as `retryAttachment` belongs in `accessibilityIdentifier`, outside the spoken copy.

### Choose where to combine and where to separate

A row of three text fragments that together identify one destination can work well as one element. Preserve a separate favourite toggle if people use it independently. In SwiftUI, [child behaviour](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior) controls the trade-off.

- `.combine` merges child properties where possible. A default action can become a named action, and some properties may be dropped. Inspect names, roles and actions after grouping.
- `.contain` groups related elements while keeping children navigable. This suits a card with multiple controls.
- `.ignore` discards child semantics. Rebuild the complete meaning and the actions when using it. Hiding an entire subtree to suppress one decorative icon also hides every control in it.

In a custom-drawn UIKit view, create `UIAccessibilityElement` objects for meaningful regions, expose them in a logical order and update their frames when panning, zooming or resizing. Use AppKit’s accessibility roles and action methods for custom Mac controls. Test by exploring at the location of the drawing as well as stepping sequentially. A correct order can hide an incorrect frame.

### Custom controls need operations

A visual five-step confidence dial has a finite range. A native picker, stepper or slider already has semantics. If the dial has a useful visual purpose, SwiftUI’s [accessibility representation](https://developer.apple.com/documentation/swiftui/view/accessibilityrepresentation%28representation%3A%29) can project an equivalent native control backed by the same binding. For truly custom behaviour, Apple’s [WWDC26 control examples](https://developer.apple.com/videos/play/wwdc2026/220/) distinguish discrete adjustment, named actions and continuous direct interaction.

A one-dimensional dial should expose its current value and support increment and decrement. Clamp at the bounds, respect the same step as touch and give meaningful values such as “Probable, 4 of 5”. A two-dimensional annotation can offer Move Up, Move Down, Move Left and Move Right, announce its new position and support Undo. Reserve direct touch for interactions whose continuous nature matters, such as playing an instrument. Test whether someone can enter and leave that mode.

A custom graph of sightings needs the trend, time interval, units, data points, gaps and any selection or filtering controls. For example, “No count recorded” changes the interpretation of a zero. Offer exact values through an accessible list or table and, where useful, [an audio graph](https://developer.apple.com/documentation/accessibility/representing-chart-data-as-an-audio-graph). Generate all representations from the same filtered series.

### Make changes perceivable without stealing attention

Prefer standard presentation and navigation transitions. Check where focus lands before overriding them. SwiftUI’s [AccessibilityFocusState](https://developer.apple.com/documentation/swiftui/accessibilityfocusstate) can target an element after it exists in the new hierarchy. A validation failure after Save may justify moving to an error summary or the first invalid field. A background upload completing while someone types rarely justifies a focus move.

For a custom transition, distinguish navigation to a new screen, rearrangement within a screen and a brief announcement. Choose the corresponding accessibility notification when the framework misses the change. Avoid speaking the same information through both a notification and a newly focused element. Coalesce progress events. Keep a durable status available for someone who missed the announcement. If the focused retry button disappears, provide a meaningful successor such as the updated attachment.

### Size the interactive region and check the gaps

The following figures come from Apple’s [accessibility control-size table](https://developer.apple.com/design/human-interface-guidelines/accessibility). They are control dimensions in points. The painted glyph can occupy much less space.

| Platform | Default | Recommended minimum |
|---|---:|---:|
| iOS and iPadOS | 44 × 44 | 28 × 28 |
| macOS | 28 × 28 | 20 × 20 |
| tvOS | 66 × 66 | 56 × 56 |
| visionOS | 60 × 60 | 28 × 28 |
| watchOS | 44 × 44 | 28 × 28 |

Start with the platform default. Apple’s general spacing examples suggest about 12 points of padding around a control with a bezel and about 24 points around the visible edges of a control without one. Inspect existing system spacing before adding any. These examples do not define a universal grid or require stacking those values between every pair of controls. A crowded strip of adjacent minimum-sized controls is a strong signal to regroup actions. For [visionOS eye targeting](https://developer.apple.com/videos/play/wwdc2025/303/), give each item at least 60 points of total space, including separation. A smaller visible object still needs room for accurate targeting.

For a small custom button, put the padded frame inside the button’s label. A SwiftUI `contentShape(Rectangle())` can include empty space within the bounds in hit testing. It cannot create extra space outside the layout. Inspect the actual hit area and accessibility frame, then try the edges and the gap between two controls. Two adjacent targets claiming the same point make the result depend on hit-testing order.

### Check independent ways to perceive and act

| Change in conditions | What should still work |
|---|---|
| Colour conveys no distinction | An icon and text distinguish failed, pending and uploaded. A line chart also uses markers or patterns. |
| Increase Contrast, Reduce Transparency or a bright photograph behind a bar | Text, selection, boundaries and keyboard focus remain legible over the actual composite. |
| Reduce Motion | A position change remains understandable from an updated label, selection or short fade. Automatic zoom and parallax subside. |
| Sound and haptics unavailable | A recording error remains visible and accessible. Caption meaningful sounds as well as speech. Supply descriptions for important visual-only events in media. |
| Voice Control or Switch Control | Visible names work as spoken commands. Scanning reaches all actions, including cancellation, without a timed gesture. |

[Apple’s contrast evaluation](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/sufficient-contrast-evaluation-criteria/) gives 4.5:1 for most text and 3:1 as common guidance for essential non-text distinctions. For an 18-point heading, the HIG’s [Accessibility Inspector table](https://developer.apple.com/design/human-interface-guidelines/accessibility) gives 3:1. For small bold text, 4.5:1 is a conservative design target, even where the inspector allows less. Measure normal and increased contrast in both appearances against the rendered background. An isolated colour swatch says little about a title scrolling across a photo.

In iOS and iPadOS **Assistive Access**, focus on essential actions, simplify multi-step interactions and follow Apple’s specific advice to confirm hard-to-reverse actions twice. Keep this exception scoped to that mode. For the general interface, let reversibility and consequences guide confirmation.

**Evidence of completion.** [Test a common task](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app) with each relevant technology independently. Upload a photo, force failure, find its status, retry, confirm the result and return to the notebook. Record the first step that required sight, precision or a second input device. A clean inspector audit leaves that question open. Any [App Store accessibility declaration](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels/) needs separate evaluation against the applicable criteria across common tasks.
