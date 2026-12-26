# 11 Input, focus and keyboards

A person selects an observation, clicks in the caption and presses Delete. The app has three possible targets, the selected observation, the attached photo and the insertion point. A destructive bug can result from treating them as one piece of state.

### Keep targets distinct

| State | Question it answers | Typical lifetime |
|---|---|---|
| Selection | Which records do commands operate on? | Can persist while a different pane has focus |
| Keyboard focus or first responder | Which view receives typing or navigation keys? | Changes while moving through the interface |
| Accessibility focus | Which element is an assistive technology exploring? | Changes independently of typing or selection |
| Hover or pointer position | Which affordance can be previewed? | Transient, may never occur |
| Active gesture | Which interaction owns movement and cancellation? | Ends on completion, cancellation or interruption |

Use the [platform focus system](https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) wherever possible. On iPad and Mac, keyboard focus can move into a detail pane while the sidebar retains selection. On Apple TV, moving focus across titles must leave activation under the viewer’s control. A preview may follow focus, but its delayed response needs to check that its item is still focused.

With SwiftUI [FocusState](https://developer.apple.com/documentation/swiftui/focusstate), give each editable target a distinct value. For repeated fields, use a stable identifier such as `Field.caption(photoID)`. A row index can point to a different photo after a sort. Bind the field once, let it mount before requesting focus and clear the binding when the field ceases to exist. A network refresh should preserve the insertion point. When removing a row, choose a sensible adjacent row or the empty state. If a sheet closes, return to its initiator where available.

### Make a command work from each entry point

A menu item, toolbar button and shortcut for the same action should resolve the same target, share the same eligibility check and produce the same change. Resolve the target in the active window. In SwiftUI, use [focused values](https://developer.apple.com/documentation/swiftui/focusedvalue) to expose an operation or current selection to commands. In AppKit route standard editing commands through the responder chain. Avoid a global keyboard listener that takes Delete from a text editor or consumes Escape before a presented control sees it.

Respect [standard shortcuts](https://developer.apple.com/design/human-interface-guidelines/keyboards) for Find, Undo, Redo and editing. Expose frequent custom commands in menus with descriptive titles and let the system localise the key equivalents. Preserve the native focus indicator. Check both ordinary keyboard navigation and Full Keyboard Access, which can reach additional controls. With two windows open, type in window B while a photo remains selected in A. Delete must edit B’s text. Undo must restore it without changing A.

### Design for incomplete text

[Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields) suit short values. Long observations deserve a text view with selection, scrolling and line breaks. Native text views also provide [character, word and line navigation](https://developer.apple.com/videos/play/wwdc2026/219/) for assistive technologies. Keep a durable field label when a placeholder disappearing would leave the value ambiguous. Show the unit next to the field.

Choose the [virtual keyboard](https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards), text content type, capitalisation and correction settings by meaning. A keyboard layout is a convenience. Pasting, hardware typing, dictation and autofill can supply other input. A temperature may need a minus sign missing from a decimal keypad. Provide a way to enter it and an explicit completion action when there is no Return key. Let Next advance, Search initiate a query and Return insert a newline where multi-line editing is expected.

Keep the editing string distinct from the parsed model value when a partial entry such as a minus sign or trailing decimal separator is valid during typing. Validate on a meaningful boundary, retain the input and explain the repair. For multi-stage input methods, UIKit exposes [marked text](https://developer.apple.com/documentation/uikit/uitextinput/markedtextrange) while a person chooses a candidate. Reformatting, truncating or submitting that provisional value can corrupt it. Exercise composition with a Japanese or Chinese keyboard, replacement in the middle of a sentence, an emoji with joined characters, dictation and Undo.

### Keep the insertion point and the last item reachable

A footer painted over a scroll view can hide the last observation even before a keyboard appears. Reserve space for the composer in the layout. In this iOS 16+ SwiftUI fragment, `observations` supplies scrollable content, `draft` belongs to the editor and `addObservation` handles submission. The limit bounds the visible editor height. A vertical [TextField](https://developer.apple.com/documentation/swiftui/view/linelimit%28_%3A%29) scrolls additional input internally.

```swift
ScrollView {
    observations
}
.safeAreaInset(edge: .bottom, spacing: 0) {
    VStack(alignment: .leading) {
        TextField("New observation", text: $draft, axis: .vertical)
            .lineLimit(1...4)
            .textFieldStyle(.roundedBorder)
        Button("Add observation", action: addObservation)
    }
    .padding()
    .background(.bar)
}
.scrollDismissesKeyboard(.interactively)
```

Keep the [keyboard safe area](https://developer.apple.com/documentation/swiftui/safearearegions/keyboard) active for interactive content. A decorative background can extend behind it independently. On iOS 26+, [safeAreaBar](https://developer.apple.com/documentation/swiftui/view/safeareabar%28edge%3Aalignment%3Aspacing%3Acontent%3A%29-9hwgb) can also extend a scroll view’s edge effect behind a custom bar. Choose one inset mechanism. Double-counting keyboard height often produces a keyboard-sized blank gap.

The fragment reserves space but cannot guarantee enough height for four lines and a button in every window. If the editor crowds out the list in landscape or at large type, reduce the visible line range or open a dedicated scrollable editor that preserves the same draft. Keep submission and error recovery reachable. Test the last line of the draft and the last row of the list separately.

For UIKit on iOS 15+, constrain the composer to the owning view’s [keyboard layout guide](https://developer.apple.com/documentation/uikit/adjusting-your-layout-with-keyboard-layout-guide). By default it tracks the docked keyboard. Enable `followsUndockedKeyboard` only for controls meant to move with a floating keyboard. Use tracking constraints near edges so a bar cannot be pushed off the top. A full-width footer may be better anchored to the safe area while the focused field scrolls clear of the floating keyboard. Test a partially overlapping keyboard across resizable iPad windows. Its intersection with the current window matters more than its total screen height.

### Keep shortcuts optional and gestures interruptible

[Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures) can accelerate frequent work. A swipe can reveal Archive, a context menu can offer Move, and a [drag](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop) can reorder photos. Provide a visible route to each important result. A drag should preview the destination, make invalid targets apparent and leave the original order intact if cancelled. Where relevant, test scrolling through a draggable region and dropping into a read-only destination.

Use [pointer feedback](https://developer.apple.com/design/human-interface-guidelines/pointing-devices) to reinforce available actions. A control revealed solely on hover disappears from the experience of touch and keyboard users. On a [Mac with a touch display](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos), preserve desktop density while allowing larger tap regions and standard touch expansion. Test switching from keyboard to touch midway through an edit.

**Regression sequence.** Place the caret at the end of a long draft, interactively dismiss the keyboard halfway, reverse the gesture, resize the window, attach a hardware keyboard and trigger a recoverable save failure. The caret, draft and intended observation must survive. The person must be able to find the error, edit and retry using the keyboard alone.
