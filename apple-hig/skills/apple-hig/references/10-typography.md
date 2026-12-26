# 10 Type, language and reading direction

A title, an observation and a timestamp have different jobs. A reader skims titles to locate an entry, reads the observation for detail and checks the timestamp to resolve ambiguity. Choose typography in that order. The hierarchy should survive a longer title, an unfamiliar script and a larger text preference.

### Specify roles before sizes

Apple’s [typography guidance](https://developer.apple.com/design/human-interface-guidelines/typography) gives the following reference values in points. Use text styles for implementation. These numbers help identify outliers in custom designs.

| Platform | Default | Recommended minimum |
|---|---:|---:|
| iOS and iPadOS | 17 | 11 |
| macOS | 13 | 10 |
| tvOS | 29 | 23 |
| visionOS | 17 | 12 |
| watchOS | 16 | 12 |

For a notebook entry, use the navigation container for the screen title, a headline for each entry, body for the observation and a secondary style for its timestamp. A warning that determines whether someone can safely leave deserves prominence. If date is the primary sort key people scan to find their work, it may need equal weight to the title. Tiny, low-contrast metadata is a poor place to hide a consequential fact.

The system font supplies optical sizing and script coverage. For custom type, test regular and bold variants, fallback glyphs, diacritics, descenders, line height and numerals with real content. A condensed face can make a counter fit but obscure similar digits. Use monospaced digits for changing values where width jitter distracts, preserving natural spacing in surrounding prose.

- **SwiftUI.** Use semantic styles such as `.body` and `.headline`. Scale [custom fonts](https://developer.apple.com/documentation/swiftui/applying-custom-fonts-to-text) relative to the role using `.custom(_:size:relativeTo:)`. Use `@ScaledMetric` selectively for associated geometry such as an inline emblem. Scaling every margin consumes the space larger text needs.
- **UIKit.** Use `UIFont.preferredFont(forTextStyle:)` or scale a base custom font through `UIFontMetrics(forTextStyle:)`. Set [adjustsFontForContentSizeCategory](https://developer.apple.com/documentation/uikit/scaling-fonts-automatically) on applicable views. Let multi-line labels grow and ensure their enclosing constraints and cells can grow too.
- **Platform differences.** [tvOS 27](https://developer.apple.com/videos/play/wwdc2026/221/) adds system-wide Dynamic Type. Test larger captions inside focused tiles from viewing distance. On native macOS, Apple documents that [dynamicTypeSize](https://developer.apple.com/documentation/swiftui/environmentvalues/dynamictypesize) does not change text size. Use native control typography and provide text size or zoom controls where reading is central.

### Reflow before truncating

Consider a row with a user-supplied title and a timestamp. Let it show both side by side when their ideal widths fit. Move the timestamp below the title when they compete. This SwiftUI example uses [ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits) on iOS 16 and later. It can respond to a narrow window, translation or text enlargement without hard-coding a breakpoint.

```swift
struct ObservationHeading: View {
    let title: String
    let capturedAt: Date

    var body: some View {
        let name = Text(verbatim: title).font(.headline)
        let timestamp = Text(capturedAt, format: .dateTime.day().month().year())
            .font(.subheadline)
            .foregroundStyle(.secondary)

        ViewThatFits(in: .horizontal) {
            HStack(alignment: .firstTextBaseline) {
                name
                Spacer()
                timestamp
            }
            VStack(alignment: .leading) {
                name
                timestamp
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}
```

The first candidate must express its real ideal width. A compressible wrapper that reports a small ideal size can accidentally keep the horizontal arrangement. The final candidate must still work when selected. Remove inherited one-line limits, fixed row heights and clipping ancestors. Supply scrolling when vertical space runs out. For a stateful editor, [AnyLayout](https://developer.apple.com/documentation/swiftui/anylayout) can switch layout algorithms while keeping the same children alive.

**Failure probe.** Change text size while the screen is visible. If the font grows only after relaunch, inspect cached metrics or missing UIKit adjustment flags. If the font grows but letters disappear, inspect constraints from the text view outwards. If the entire detail view becomes inaccessible, check the scroll container and persistent footer. Restricting Dynamic Type across the screen hides all three defects. The [Larger Text label](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/larger-text-evaluation-criteria/) has its own evaluation rules. The app needs to support enlargement to at least 200% or the system maximum through Dynamic Type or an equivalent app control. System Zoom and Hover Text alone do not qualify.

### Localise a complete thought

Keep the display of user content separate from translatable interface copy. An observation titled “Open” should stay exactly as entered. A button called “Open” needs a verb translation. A filter called “Open” may describe a state. Give translators context and distinct keys where meanings diverge.

Use one localisable unit for a message such as `Text("\(count) photos waiting to upload")`. Configure its plural variations in the [string catalogue](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog) and verify extraction during the build. The interpolated expression alone does not supply all grammatical forms. Test counts of zero, one, two and larger values in each supported language, including languages with several plural categories. Localise accessibility actions, menu items, alerts, empty states and permission explanations alongside the main screen.

When using [Xcode’s localisation tools for agents](https://developer.apple.com/documentation/xcode/localizing-your-app-using-agents), keep a product glossary. Mark names that remain unchanged, explain the difference between removing an attachment and deleting its source, and check placeholder types and positions. Review consequences, tone and idiom in context with a fluent reader. An interface that fits can still promise the wrong outcome.

### Preserve what a value means

Use [Foundation format styles](https://developer.apple.com/documentation/foundation/formatstyle/) for dates, times, numbers, units and currencies. Keep stored values independent of their presentation. A locale tells how to present a currency amount. Its currency code belongs to the amount. A temperature needs a unit during parsing as well as display. Provide units in accessible values and table headers.

A photo’s capture instant and a survey’s calendar date have different semantics. If a survey belongs to 11 May at the observation site, retain the relevant calendar and site time zone when resolving it. A local-midnight timestamp rendered in the traveller’s current zone can shift the survey to the previous day. Test a time-zone change, a daylight-saving transition and a region using a decimal comma. Keep machine-readable export formats explicit.

### Mirror only what follows reading order

Apple’s [right-to-left guidance](https://developer.apple.com/design/human-interface-guidelines/right-to-left) distinguishes the direction of an interface from the direction of the content it displays.

| Meaning | Behaviour in an Arabic interface |
|---|---|
| Back, next, ordered thumbnails, an ordinary progress scale | Follow reading direction. Check that labels and endpoints move with the control. |
| Turn east, rotate clockwise, photo, logo, checkmark | Preserve physical direction or artwork. |
| Short titles in a list | Align the list consistently to the interface’s leading edge. |
| A long English observation in an Arabic notebook | Let the paragraph follow its own language. Check selection and punctuation. |
| A number embedded in mixed scripts | Preserve digit order and use locale-aware formatting. Inspect adjacent symbols and brackets. |

Prefer leading and trailing constraints, native layout direction and direction-aware symbols. Applying a second manual flip can undo correct system behaviour. In [Xcode’s Run scheme](https://developer.apple.com/documentation/xcode/testing-localizations-when-running-your-app), vary app language and region independently. Test long translated copy and mixed-script content in a narrow window at large type. A mirrored preview exposes geometry errors. Real text exposes shaping, word breaks and bidirectional punctuation.
