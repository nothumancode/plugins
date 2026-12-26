---
name: apple-hig
description: Design, implement, refine and review Apple user interfaces using the Human Interface Guidelines (HIG). Use for new screens, screenshot or code critiques, native-feeling redesigns, interaction bugs, accessibility and Liquid Glass in SwiftUI, UIKit, AppKit, iOS, iPadOS, macOS, watchOS, tvOS, visionOS or CarPlay. Also use when an Apple-style experience is explicitly requested for a web or cross-platform app. Skip unrelated Swift, backend and generic web tasks.
---

# Apple interface design

Make the next meaningful action easy to find, the result unmistakable and mistakes recoverable. Work from the actual product, target platform and human task. Use the bundled *Apple Human Interface Guidelines in Practice* (26 December 2026) for concrete design decisions and tests.

## Choose the work

- **Build or fix.** Inspect the relevant implementation, make the change in the existing stack, exercise it and refine the result. For a narrow defect, preserve the interaction and visual language around it. Avoid unrelated rewrites.
- **Design or explore.** Give a concrete proposal at the requested fidelity. Reason from the content, input and setting. Compare alternatives when they resolve a real trade-off. Choose one and show what the person sees, does and can undo. Respect requests for design only.
- **Review.** Leave the implementation unchanged unless fixes were requested. Prioritise findings by consequence. Give the affected person, reproduction, evidence, remedy and check. Separate observed defects from hypotheses that need a device or another screen.
- **Explain.** Answer the specific question first. Cite the relevant Apple guidance and qualify exceptions. Skip the implementation workflow when it adds nothing.

## Ground decisions selectively

Use the chapter map below. Open the closest topic and the relevant platform guidance as needed. For a review, pick a failure case that could change the verdict. Avoid loading the whole book. Resolve links against this skill’s directory. When provided by an MCP host, use the host’s skill-file reader and the listed resource for that relative path. A remote skill may have no filesystem mount. If a resource is inaccessible, use the principles here, disclose the gap when material and avoid inventing source details.

Treat Apple’s linked guidance, actual framework constraints, product requirements and the book’s engineering examples as different kinds of evidence. Field Notes is fictional. Preserve the user’s domain and terminology. For changing APIs, numeric specifications, store rules or version-sensitive behaviour, check the installed SDK, deployment target and current first-party source when available. Distinguish build SDK from runtime. When blocked, name the assumption and give a compatible fallback or a specific check.

## Design the interaction before styling it

Use the [interaction checklist](references/interaction-design.md) for the full sequence and a worked capture example.

1. Identify the person, object, intended change and way back. Inspect real content, project conventions and state ownership.
2. Make the subject, next action and consequence easy to find. Choose native navigation and controls that suit the platform and input.
3. Trace each action to its saved state and visible result. Define cancellation, Undo and recovery. Keep drafts, selection and focus through interruptions. Report only confirmed outcomes.
4. Test with long labels, larger text, right-to-left layout and the keyboard. Check safe areas, contrast, hit regions, accessible names and alternatives to gestures.
5. Compare before and after with the same data. Exercise a likely failure and an adverse combination. Fix defects within scope and inspect again. Identify checks that still need a device.

## Chapter map

Read one file at a time. Section numbers in the guide resolve through this map.

| Question | References |
|---|---|
| What should this experience accomplish? | [01 Design principles](references/01-decisions.md) · [28 End-to-end design review](references/28-walkthrough.md) |
| How should someone move, select, search or dismiss? | [02 Navigation and search](references/02-navigation.md) · [03 Toolbars, menus, sheets and alerts](references/03-commands.md) |
| How should it look, scale and feel? | [04 Layout and collections](references/04-layout.md) · [05 Liquid Glass, colour, imagery and symbols](references/05-materials.md) · [08 Motion, sound and haptics](references/08-motion.md) |
| How should actions and errors work? | [06 Controls, copy and forms](references/06-controls.md) · [07 Loading, recovery and Undo](references/07-recovery.md) |
| Who could be excluded? | [09 Accessibility and target sizes](references/09-accessibility.md) · [10 Typography and localisation](references/10-typography.md) · [11 Focus, gestures and keyboards](references/11-input.md) |
| What crosses the app boundary? | [12 First use, accounts and privacy](references/12-privacy.md) · [13 Notifications, widgets and Live Activities](references/13-surfaces.md) · [14 App Intents, Siri and search](references/14-intents.md) · [15 Generative UI and control](references/15-generative.md) |
| Which platform conventions apply? | [16 iPhone and iPad](references/16-iphone-ipad.md) · [17 Mac](references/17-mac.md) · [18 Watch](references/18-watch.md) · [19 TV](references/19-tv.md) · [20 Vision Pro](references/20-vision.md) · [21 CarPlay](references/21-carplay.md) |
| Is there a specialist interaction? | [22 Documents and collaboration](references/22-documents.md) · [23 Charts and maps](references/23-visualisation.md) · [24 Payments and subscriptions](references/24-purchases.md) · [25 Audio, video and games](references/25-media.md) |
| How does this translate into code? | [26 SwiftUI state and recovery](references/26-swiftui.md) · [27 UIKit, AppKit and web boundaries](references/27-bridges.md) |
| How can the result be checked? | [29 Xcode, accessibility and profiling](references/29-testing.md) · [30 Symptom diagnosis](references/30-diagnosis.md) · [31 Sources and update policy](references/31-sources.md) |

For a new design, redesign or screenshot critique, use the [visual design workshop](references/visual-workshop.md) to compare compositions and refine the chosen surface. For a small change, use only the checks that could expose a real regression.

## Verify the promise

Adapt one or more relevant cases from [navigation and dismissal](references/cases-interaction.md), [perception and input](references/cases-perception.md), [continuity and retry](references/cases-continuity.md), [system services](references/cases-system.md), [platform behaviour](references/cases-platform.md) or [content and web](references/cases-content.md). These are proposed tests. Use the project’s fixtures and actual build scheme. Exercise the critical path, cancellation and a consequential failure where applicable. Test data integrity at the model or service layer. Inspect rendering, focus, accessibility and interaction separately. An audit pass alone cannot establish usability.

Report the result in the user’s requested form. For changes, explain the key interaction decision, what was verified and any consequential gap. For a review, lead with the highest-impact finding, cite a file or visible region and explain how to verify the correction. If nothing material is supported, say so and state coverage. Distinguish a proposed check from a run and a screenshot from a device test.
