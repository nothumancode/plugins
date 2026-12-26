# 18 Apple Watch

What can a person finish before lowering their wrist? For Field Notes, marking the time of a sighting can be valuable even if the description comes later. Asking for a title, species, location, notebook and photograph in sequence turns a quick capture into a transcription task. A useful [watchOS experience](https://developer.apple.com/design/human-interface-guidelines/designing-for-watchos) can stand on its own for that one action.

### Choose the point of entry

| Need | Surface | Example and limit |
|---|---|---|
| Repeated glance throughout a day | [Complication](https://developer.apple.com/design/human-interface-guidelines/complications) | Today’s count and a route to its source. A stale count needs a comprehensible fallback |
| Information that becomes relevant in context | [Smart Stack widget](https://developer.apple.com/documentation/widgetkit/widget-suggestions-in-smart-stacks) | The current survey, with a suggested relevance interval. Placement remains under system and user control |
| A specific activity in progress | [Live Activity from iPhone](https://developer.apple.com/watchos/) where applicable | Elapsed time on an active survey. End the presentation when the survey ends |
| A time-sensitive event worth interrupting someone for | Actionable notification | A scheduled check is due. Offer Snooze if the person can actually defer it |
| Creating, reviewing or correcting a record | Watch app | Record a timestamp locally, show the result and allow correction |

A complication leading to today’s observations should open that subset directly. When the day has changed since the last timeline update, make the actual date explicit. Decide whether the link denotes the displayed date or the current day and keep the title, query and count consistent.

### Make the Crown predictable

Use the [Digital Crown](https://developer.apple.com/design/human-interface-guidelines/digital-crown) for vertical travel through a list or a short collection of peer pages. Let the system manage scrolling. A chart that scrubs through time should enter a distinct inspection state before consuming rotation that would otherwise navigate. Show the selected time as it changes, and make the return to scrolling obvious.

On supported hardware with watchOS 11 or later, [double tap](https://developer.apple.com/documentation/watchos-apps/enabling-double-tap) can trigger a button or toggle designated with `.handGestureShortcut(.primaryAction)`. Consider a frequent, reversible action on a stationary screen, such as pausing a timer. Leave [default navigation](https://developer.apple.com/design/human-interface-guidelines/gestures) available in scrolling lists and vertical tabs. Keep the visible button operable without the gesture. Check what an accidental second activation would do.

Allow backgrounds to extend into curved corners. Keep titles and controls within the usable shape. SwiftUI’s `.scenePadding(.horizontal)` can align text with system margins across [watch sizes](https://developer.apple.com/documentation/watchos-apps/supporting-multiple-watch-sizes). Verify the longest status at a large text size on the smallest supported display. A control reachable by scrolling is usually preferable to a label compressed beyond recognition.

### Treat the lowered wrist as a real state

[Always On](https://developer.apple.com/design/human-interface-guidelines/always-on) changes the audience, brightness and update frequency. Reduce visual noise, settle motion and preserve the layout so the same value is easy to find on waking. Mark sensitive views with `.privacySensitive()` and explicitly withhold highly sensitive details such as a protected location. Use [reduced luminance and timeline cadence](https://developer.apple.com/documentation/watchos-apps/designing-your-app-for-the-always-on-state) to choose an appropriate static representation or time precision. Derive elapsed time from a timestamp. Counting rendered seconds will drift.

**Acceptance run.** Disconnect the paired phone, mark a sighting and lower the wrist immediately. Raise it, inspect the record and reconnect. This design promises a locally saved marker, a single subsequent transfer and a recovery path if transfer fails. Verify all three separately. If local persistence fails, a success haptic would be misleading.
