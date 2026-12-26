# 05 Materials, colour, imagery and app identity

### Decide which layer owns the effect

Apple’s [materials guidance](https://developer.apple.com/design/human-interface-guidelines/materials) gives Liquid Glass a functional role in controls and navigation on supported platforms. The observation text, graph and photographs live in the content layer. A floating tool for annotating an image can belong to the control layer. A translucent shape behind every paragraph weakens this distinction and makes the background part of every contrast calculation.

| Element | Starting treatment | Failure to look for |
|---|---|---|
| Notebook page, form, chart | System content surfaces and semantic text styles | Multiple translucent panels make the data hard to read |
| Native bar, search control, sheet or sidebar | Let the system render its current treatment | A legacy fill or blur obscures the system edge treatment |
| Custom floating control over changing text | First consider a native button or toolbar, then regular glass where supported | Text beneath the control competes with its label |
| Media control above a photograph | Consider clear glass if preserving the image is important | White controls disappear over snow or sky |
| Supplementary content within a page | Solid surface or an appropriate standard material | The element looks draggable or tappable when it is static |

Regular glass adjusts for the material beneath it. Clear glass trades some separation for a better view of rich media. For clear glass over bright content Apple suggests considering a dark layer at **35% opacity**. That is a conditional starting point for this specific use. Inspect real content and avoid double dimming where AVKit already supplies it. Check light and dark imagery, Reduce Transparency, Increase Contrast and the range of [system glass preferences](https://developer.apple.com/videos/play/wwdc2026/101/). A tuning control on one OS release does not guarantee the same appearance on another.

### Migrate one layer at a time

Build the existing interface using the target SDK, then inspect system controls before introducing custom effects. Apple’s [adoption guide](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) explains the automatic changes. Treat old toolbar appearance proxies, opaque backgrounds, fake separators, manually rounded sheets, custom title insets and fixed bar heights as suspects. Remove one override at a time and compare scroll, contrast and focus in the same content state. Preserve overrides that still serve a demonstrated need.

The build SDK, the deployment target and the OS running the app are three distinct facts. Apple’s [compatibility key documentation](https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility) and [framework engineer clarification](https://developer.apple.com/forums/thread/838637) explain that the 27 SDKs ignore `UIDesignRequiresCompatibility` on the listed platforms even for an earlier deployment target. An availability check can protect a newer API. It cannot restore a previous SDK’s appearance. Keep a functional older-system treatment and verify it on the older runtime.

**The scroll test.** Place a dense paragraph, then a bright photograph, under a toolbar while scrolling. Begin with the automatic scroll edge effect on the scrolling surface behind floating controls. Use one treatment per relevant view, allowing separate panes to handle their own scrolling. A second gradient can make the first few rows look permanently disabled. Confirm controls remain readable during scrolling and all content is exposed at rest.

Custom glass is most useful where a standard control cannot express the interaction. In SwiftUI, apply the effect after modifiers that determine visible shape and padding. A [GlassEffectContainer](https://developer.apple.com/documentation/swiftui/glasseffectcontainer) coordinates nearby effects and their transitions. Its spacing governs how early shapes merge. If shapes touch when stationary, compare that value with the actual space between views. Use an interactive treatment for a real interactive element and retain button semantics. An optical reaction does not give a drawing a keyboard action. See [custom glass techniques](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views).

Nested curves look deliberate when their centres agree. Use platform shapes and container-relative geometry where appropriate. Applying the same fixed radius to a large surrounding panel and a tightly inset button often makes the gap look uneven. Inspect the result in the window, including clipped focus rings and shadows.

### Build a vocabulary of colours

Name colours by purpose. In SwiftUI, primary and secondary foreground styles communicate prominence, and tint can indicate an action. In UIKit, label, secondary label, system background and grouped backgrounds describe roles. In AppKit, use dynamic label, control and selection colours appropriate to the window’s active state. Resolve appearance-dependent colours at display time. A cached concrete colour on a drawing layer may need refreshing when appearance or contrast changes.

A brand green can signify interactive elements, but using the same green for healthy sync, selected rows and decorative headings creates ambiguity. Use a checkmark and text for a completed transfer. Keep a persistent selection treatment. Reserve warning colours for meaningful distinctions. Test the composite rendered surface, including translucency and overlays, with Differentiate Without Color enabled. Check again in greyscale. See [colour](https://developer.apple.com/design/human-interface-guidelines/color), [Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode) and §09.

Respect the system appearance by default. Dark Mode needs its own hierarchy of surfaces, contrast and image edges. Preserve the colour of photographs and user artwork. Consider containing a glaring white document within a neutral viewer. A dark-only media experience can make sense when it serves viewing conditions. Check the transition out to a system picker and back.

### Treat imagery as information

[Images](https://developer.apple.com/design/human-interface-guidelines/images) can provide evidence, identity or atmosphere. A thumbnail can crop to fill when the full image opens easily. A detail view used to identify a species should initially reveal the whole photograph, honour orientation and support closer inspection. Anchor annotations in image coordinates. Recompute their displayed positions after rotation, zoom and changes of crop. Give an attachment a fallback label and report when the original is unavailable offline.

Use appropriate resolution and colour profiles. Downsample for the rendered size at the target display scale rather than decoding dozens of camera originals into a list. Keep the original available for full-resolution export. Test wide-colour artwork on different displays, extreme aspect ratios, portraits with important content at the edge and a transparent logo on both appearances.

[SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols) track type weight and scale. Pick a symbol for its established meaning, check availability, localised variants and restrictions in the SF Symbols app, and provide a fallback for older systems. Monochrome reinforces shape, hierarchical rendering distinguishes layers, palette rendering assigns chosen tones and multicolour uses intrinsic colours where available. Verify what survives a toolbar’s rendering style. A symbol-only command still needs a name. Use a labelled button whose visual style hides the title when appropriate. For [custom icons](https://developer.apple.com/design/human-interface-guidelines/icons), match optical weight and baseline, allow for asymmetric shapes and avoid text baked into pixels.

### Carry identity outside the window

An [app icon](https://developer.apple.com/design/human-interface-guidelines/app-icons) is a recognition problem at small size. Start with a distinct silhouette. Put essential elements near the centre and supply unmasked layers so the system can apply the platform shape. Test in a crowded grid, under appearance variants and at notification size. A recognisable folded notebook corner may survive where a line drawing of a heron, a date and an initial all collapse.

Apple describes both bitmap and layered Icon Composer inputs for iOS, iPadOS, macOS and watchOS. Layered artwork gives more control over effects and colour. A bitmap may be segmented by the system, so inspect the result. Check the separate tvOS and visionOS specifications. Use current [Apple Design Resources](https://developer.apple.com/design/resources/) for production grids and previews. Continue the [brand](https://developer.apple.com/design/human-interface-guidelines/branding) through imagery, voice and precise interactions. A launch delay to display a logo charges every returning user for a moment of branding.
