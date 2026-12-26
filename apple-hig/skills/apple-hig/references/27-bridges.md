# 27 UIKit, AppKit and web content

### Choose the smallest boundary that preserves behaviour

A mature UIKit document browser already knows which window owns the file, how to restore selection and how to respond to keyboard commands. Rewriting it to add a SwiftUI inspector introduces several unrelated risks. A smaller change hosts the inspector, feeds it the selected object or an edit session, and returns named actions to the existing owner. An equivalent approach works with a Mac document window.

| Boundary | Native tool | Responsibility that remains with the host |
|---|---|---|
| SwiftUI screen within UIKit | [UIHostingController](https://developer.apple.com/documentation/swiftui/uihostingcontroller) | Presentation, containment, navigation ownership and lifecycle |
| SwiftUI region within AppKit | [NSHostingView](https://developer.apple.com/documentation/swiftui/nshostingview) or hosting controller | Window sizing, responder chain, menu validation and focus |
| UIKit or AppKit control within SwiftUI | [UIViewRepresentable](https://developer.apple.com/documentation/swiftui/uiviewrepresentable) or [NSViewRepresentable](https://developer.apple.com/documentation/swiftui/nsviewrepresentable) | Model changes, stable identity, layout proposals and teardown |
| Web document within a native app | [WKWebView](https://developer.apple.com/documentation/webkit/wkwebview) | Navigation policy, surrounding controls, integration with system presentations and safe areas |

**One owner per responsibility.** If UIKit supplies the navigation controller, avoid a second visible SwiftUI navigation bar for the same path. A sheet can own an independent stack for its internal steps. A Mac window owns the responder chain even when SwiftUI supplies a section of content. In each arrangement, verify the visible title, Back behaviour, dismissal, keyboard equivalents, Undo target and toolbar owner after focus crosses the boundary.

### UIKit details that affect what the person sees

For [custom containment](https://developer.apple.com/documentation/uikit/creating-a-custom-container-view-controller), add the child controller, insert and constrain its view, then call `didMove(toParent:)`. On removal call `willMove(toParent: nil)`, remove the appropriate constraints and view, and remove the child from its parent. Adding only the view can leave a superficially correct image with broken lifecycle and rotation behaviour. Verify the child receives expected appearance changes when another presentation covers it.

In [diffable collection views](https://developer.apple.com/documentation/uikit/updating-collection-views-using-diffable-data-sources), use unique stable identifiers for sections and items. Build snapshots from one consistent model revision. When the same item’s text or thumbnail changes, explicitly refresh that content through the appropriate update mechanism. A new snapshot with unchanged IDs alone may leave the old caption visible. Reconfigure all relevant visual and accessibility properties together. A reused “Uploaded” value can outlive a changed icon.

On a self-sizing cell, constrain the vertical chain from top to bottom. Let labels acquire an actual width before measuring a multiline height. Test an image that appears late, a long translation and the switch into editing mode. When a live update reorders a list, derive the action target from the item identifier rather than an index path captured earlier.

For dirty sheets, the following UIKit fragment illustrates a blocked gesture followed by an explanation. It assumes an existing presenter that retains the delegate, assigns it to the actual presented controller’s presentation controller and routes its own Cancel button to the same decision. If a navigation controller wraps the editor, check which controller was presented.

```swift
import UIKit

@MainActor
final class DraftDismissal: NSObject, UIAdaptivePresentationControllerDelegate {
    var hasUnsavedEdits = false
    var requestDiscardDecision: () -> Void = {}

    func presentationControllerShouldDismiss(
        _ presentationController: UIPresentationController
    ) -> Bool {
        !hasUnsavedEdits
    }

    func presentationControllerDidAttemptToDismiss(
        _ presentationController: UIPresentationController
    ) {
        if hasUnsavedEdits { requestDiscardDecision() }
    }
}
```

The [attempt callback](https://developer.apple.com/documentation/uikit/uiadaptivepresentationcontrollerdelegate/presentationcontrollerdidattempttodismiss%28_%3A%29) is useful precisely when the gesture was prevented. Wire the decision before presenting, prevent repeated prompts and keep the current draft alive until the person chooses. Programmatic dismissal also needs a deliberate data policy. SwiftUI’s [interactiveDismissDisabled](https://developer.apple.com/documentation/swiftui/view/interactivedismissdisabled%28_%3A%29) only addresses part of this behaviour.

### Avoid circular updates across a bridge

Suppose a native text view reports a selection change to its SwiftUI coordinator. SwiftUI recomputes, writes the entire string to the text view and resets the caret to the end. A second selection event follows. What appears to be dropped keyboard input is a cycle between the two representations.

- In creation, install the native view, delegates and stable configuration once. In updates, compare the current and desired values before writing. Keep coordinator callbacks current when the enclosing value changes.
- Preserve selection, marked text, scroll offset and first-responder status. Handle simultaneous remote edits as a product decision. Replacing the entire buffer during composition can corrupt multi-stage input.
- Route events to the owner without reflecting a programmatic update back as a new user action. Remove observers and cancel view-owned work during teardown. Verify reopening the view does not double subscriptions.
- On the Mac, validate menu items against the key window and active responder. Try Undo with focus first in the caption, then in the document canvas. A global handler can appear correct until a second window opens.

### Respect the web platform inside an Apple product

For an existing web app or embedded editor, HIG principles help define understandable navigation, state and feedback. HTML, browser conventions and web accessibility standards determine much of the implementation. CSS that imitates the current system materials will not supply native keyboard routing, selection or safe-area policy.

Use links for destinations and buttons for actions. Associate labels and field errors programmatically. Keep zoom available, preserve a visible focus indicator and support browser Back for real navigation. A [modal web dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) needs an accessible name, meaningful initial focus, a contained tab sequence, inert background, a close path and a logical focus destination on return. A nonmodal inspector should continue to permit work outside it.

With an edge-to-edge web layout, [WebKit safe-area insets](https://webkit.org/blog/7929/designing-websites-for-iphone-x/) can protect important controls. The following example assumes the page deliberately opts into full-viewport coverage with `viewport-fit=cover`. It shows physical left and right inset values because hardware obstructions stay on physical edges even when text direction changes. The 1 rem value is a sample content gutter.

```css
.reader {
  padding: 1rem;
  padding-top: max(1rem, env(safe-area-inset-top, 0px));
  padding-left: max(1rem, env(safe-area-inset-left, 0px));
  padding-right: max(1rem, env(safe-area-inset-right, 0px));
  padding-bottom: max(1rem, env(safe-area-inset-bottom, 0px));
  overflow-wrap: anywhere;
}
```

A bottom inset cannot predict the software keyboard. When a native host already reserves space, avoid applying it twice. Check the true visible viewport with the keyboard open, browser bars changing, text enlarged and a multiline composer growing. A fixed bottom bar outside normal flow needs to reserve its own measured space. Keep the last line reachable even after rotation.

Apply [WCAG reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) to ordinary vertically scrolling content at a width equivalent to 320 CSS pixels, accounting for its defined exceptions. The [web target-size criterion](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) uses 24 by 24 CSS pixels and specific exceptions. It has a different scope and unit from Apple’s native control table in §09. Keep important touch actions comfortably sized and spaced in either environment. Test the transition from a native toolbar into the web document and back with VoiceOver and keyboard alone.
