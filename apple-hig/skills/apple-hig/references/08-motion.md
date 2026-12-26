# 08 Motion, sound and touch feedback

### Decide what changes between frames

A transition is useful when it explains where something went, who caused the change or which item is now active. A photo expanding from its thumbnail preserves identity. A confirmation returning to its initiating tool explains that the work is complete. Animating all the rows whenever an unrelated sync timestamp changes makes the list feel unstable.

Use [system motion](https://developer.apple.com/design/human-interface-guidelines/motion) for conventional transitions. For a custom interaction, identify the starting object, ending object, trigger, interruption behaviour and a reduced-motion alternative. Let gesture-driven motion follow the person’s direction and pace. On cancellation, return to a valid state. Avoid delaying the next input for the sake of finishing an animation.

| Event | Useful feedback | Lower-motion equivalent |
|---|---|---|
| Select a photo | Expand from the correct source when it still exists | Present the image directly with a clear title and return route |
| Reorder an observation | Nearby rows yield to the moving item | Move immediately and expose the new position |
| Save a correction | Update the affected text and status | Same update without travel or bounce |
| Detect a repeated failure | Show a persistent explanation and action | Keep the explanation stationary |
| Follow live values | Keep axes and labels stable as values change | Refresh values without animated interpolation |

### Scope animation to the state change

In SwiftUI, an animation attached high in the hierarchy can affect unrelated updates during the same [transaction](https://developer.apple.com/documentation/swiftui/transaction). Tie animation to the value that carries the intended meaning. Give matched elements stable identities. If the source thumbnail has scrolled out or was deleted, use a plain transition. A completion callback should never be the sole owner of a data commit. Animations can be interrupted, replaced or suppressed.

For [Reduce Motion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion), remove large translation, zoom, parallax and unnecessary repeated motion. Preserve the destination, selection, changed value and way back. A short fade may still help if tolerated. Respect stricter preferences where available. Make autoplay, flashing content and motion-heavy scenes controllable. On spatial displays keep the person’s physical comfort central to the design, as discussed in §20.

**Interrupt the happy path.** Open, reverse and reopen the same detail quickly. Resize during presentation. Delete the source through a second window. Turn on Reduce Motion and repeat. Check for duplicated views, invisible hit targets, lost focus, jumpy scroll anchors and an interaction that remains locked after the visual effect ends.

### Choose feedback by meaning and capability

Use [system haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) according to their established meaning. A selection change can mark a discrete step. An impact can reinforce a physical contact. A notification pattern can convey the outcome of a meaningful action. If a native control already produces feedback, a second pulse may feel like a double activation. High-frequency events quickly make even a pleasant pattern tiring.

Use SwiftUI’s [SensoryFeedback](https://developer.apple.com/documentation/swiftui/sensoryfeedback) on supported systems or the appropriate concrete [UIKit generator](https://developer.apple.com/documentation/uikit/uifeedbackgenerator). Tie success feedback to the transition into confirmed success. Reopening a saved observation should not play it again. Consider the actual hardware, preferences and connected accessories. Haptics can interfere with a recording. A silent device, an absent actuator or a disconnected headset must leave the result comprehensible.

Sound can mark the start and end of a recording when appropriate. Pair it with an accessible state and visible elapsed time. Avoid leaking private information through spoken audio. Respect the system’s audio conventions and make custom sounds proportionate to the setting. For interruptions, routing and playback, see §25.
