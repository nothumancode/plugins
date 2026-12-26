# 13 Notifications, widgets and Live Activities

### Choose by the lifetime of the information

| Reason to look | Surface | Field Notes example |
|---|---|---|
| The person is working here now | Inline state | An image upload pauses beside the attachment |
| A discrete event deserves attention away from the app | Notification | A collaborator requests a review |
| A person wants a recurring glance at changing information | Widget | Number of observations awaiting review |
| A task has started, changes often and will end | Live Activity | Progress of a timed survey |
| The person wants to trigger a familiar command | System control | Start a survey with a preset duration |

These can share a data source. Each should earn its own interruption or placement. A survey timer might warrant a Live Activity and an optional end alert. A push for every elapsed minute would rapidly undermine both.

### Earn attention one event at a time

Ask for notification access when someone switches on **Review Requests**, with an explanation of the benefit. Read [current notification settings](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications) because permission, sounds and badges can change separately. Provisional authorisation can deliver a quiet trial where supported. Keep a review queue in the app for people who decline notifications or miss delivery.

Apple’s [interruption levels](https://developer.apple.com/design/human-interface-guidelines/managing-notifications) describe urgency from the recipient's perspective. Passive suits information that can wait. Active is the default for useful arrivals. Time Sensitive is for events requiring immediate attention, occurring now or within an hour, subject to the person’s settings. A scheduled event within an hour alone does not establish urgency. Critical alerts concern urgent health or safety and require a special entitlement. Promotions require explicit opt-in and have no place in the elevated levels. Provide in-app preferences to change notification choices. Keep these distinct from the operating system’s authorisation to deliver alerts.

For a team notebook a useful title is “Review requested”. The body can say “An observation is ready for review.” Suppress precise locations, private text and thumbnails by default. Supply generic text for hidden previews. Tapping opens the specific review after checking access. An action such as **Remind Me Tomorrow** can add value if the app actually schedules that reminder. An **Open** button duplicates the tap. Update the visible thread quietly when it is already open. Follow Apple’s [notification guidance](https://developer.apple.com/design/human-interface-guidelines/notifications) on duplicates and keeping the unread notification badge accurate across devices.

### Design a widget for interruption and delay

A small widget can answer “How many reviews are waiting?” A medium one might add the next two due dates. A larger family earns its space through extra information. Build separate layouts where reading order changes. Use realistic fictional data for gallery previews, a recognisable placeholder while loading and a meaningful state for zero outstanding reviews. The last two should be visually distinguishable.

[WidgetKit schedules reloads](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date) within a budget. Precompute timeline entries for predictable changes such as deadlines. Use system date rendering for advancing time. Request a reload when an unpredictable change lands. The system may reload later than requested, so make old data recognisable with a timestamp such as “3 pending at 09:10”. If the information becomes misleading with age, prepare a later entry that omits the count and opens the review queue.

Use links for navigation and [intent-backed buttons or toggles](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities) for contained actions. Persist the change or its pending state before the intent returns so a refreshed timeline can read it. A delayed server rejection must reconcile the optimistic display. Test an interaction when the containing app has never run in this session.

**Rendering checks.** Inspect [full-colour, accented and vibrant modes](https://developer.apple.com/design/human-interface-guidelines/widgets) wherever supported, including clear or tinted appearances, removed backgrounds, reduced luminance and StandBy's red Night Mode. Give pending and completed states distinct shapes or words. Mark private fields with [`privacySensitive()`](https://developer.apple.com/documentation/widgetkit/creating-a-widget-extension) for system redaction where applicable. This cannot guarantee secrecy on an unlocked shared display. Apple’s October 2026 guidance notes that a small widget on the Apple HomeView Modular face may be visible to the whole household. Prefer a safe summary for such placements.

### Keep a Live Activity honest after the app disappears

Design all four [presentations](https://developer.apple.com/design/human-interface-guidelines/live-activities) around the same event. For a 30-minute survey, compact pairs a survey symbol with the remaining time. Minimal uses a recognisable progress ring. Expanded adds **Pause** and the number of observations. The Lock Screen shows the end time and current status. For limited width, shorten the time format or use the ring before shrinking text. Where available, read `isDynamicIslandLimitedInWidth`. Check landscape, competing activities and Apple Watch. Also check CarPlay, which deactivates interaction with Live Activity controls.

The [ActivityKit lifecycle](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities) has direct design consequences.

- Check `areActivitiesEnabled`. The survey must still work inside the app when Live Activities are disabled.
- Keep combined static and dynamic data within ActivityKit’s 4 KB limit, including updates. Store stable identity in the attributes and changing values in the content state. Derive a countdown from a deadline, freezing the remaining interval on pause. The presentation cannot fetch network or location updates. Changes arrive from the app or ActivityKit pushes.
- Set a meaningful `staleDate` for expiring information. When stale, replace unverifiable claims like “Uploading now” with “Last update 09:10”. Discard out-of-order events before publishing a new state.
- End the activity with its final outcome as soon as the task ends. Choose how long the result remains visible. Apple documents up to eight active hours and up to four additional hours of Lock Screen retention. Store longer-running work in the app. Removing a presentation should have a clearly distinct effect from stopping a survey.

For a [system control](https://developer.apple.com/design/human-interface-guidelines/controls), test the symbol alone. Some placements omit the title. A button starts one action. A toggle represents persistent state and needs recognisable on and off symbols. Configure required choices when adding the control, update it after external changes, and check both privacy and authorisation on the Lock Screen.
