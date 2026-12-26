# 28 Worked design review of a capture flow

### The request

“People finish their first photo, land in the notebook and have to scroll for the next camera button. Keep capture available.” The first report describes a discoverability problem. It leaves open whether a persistent floating button is the best fix.

Reproduce it with an empty notebook and one containing 100 entries. Observe where focus and scroll position land after capture. Identify what the camera will do from a notebook, a search result, an existing observation and a read-only shared view. Compare three approaches against the same conditions.

| Candidate | What it does well | Cost in this interface |
|---|---|---|
| Large first-use action at the top of the list | Explains the first observation and its destination | Moves offscreen and wastes space after the first use |
| Persistent native toolbar command with a labelled camera symbol | Participates in system placement, keyboard and accessibility conventions | May move into overflow, or become less visible while a bar minimises |
| Custom floating button over the list | Keeps a thumb-sized action close during repeated capture | Requires reserved space, hit testing, contrast over photos and checks against bars, keyboards and assistive focus |

**Choice for this product.** Use the empty-state explanation until the first record appears. Keep a primary camera command in the native notebook toolbar in both states. Use a context-specific Add Photo action inside an existing observation. If observation in the field shows that the toolbar action disappears or requires an extra gesture at the critical moment, test a persistent bottom accessory or dedicated repeated-capture mode. Prioritise whichever passes the reachability test with the least interference.

### Specify the complete route

1. **Entry.** The person opens Wetlands and is looking at an older row. Capture derives its target from the visible notebook and current account. A generic search across several notebooks needs a visible destination choice. An editor uses its own observation ID.
2. **Permission.** Request camera access at the intentional action. If denied, preserve context, explain how to regain access when appropriate and keep an alternative such as attaching an existing photo or adding text. No new observation exists merely because the camera opened.
3. **Capture.** Present the standard experience or a custom viewfinder justified by a real requirement. Show retake and exit. Avoid interaction that obscures the subject or misstates what will be cropped.
4. **Review.** Show the chosen notebook, preview and caption. A second photo joins the current draft only when the interface says so. If the product saves as soon as the shutter fires, use a different review and undo policy from this explicit-save design.
5. **Save.** Disable duplicate activation during the write. Store the photo and metadata together or journal enough to repair partial completion. Do not clear the draft until its replacement is recoverable. A disk-full failure keeps the editor with a precise error and a viable exit.
6. **Return.** In the ordinary recent-first list, reveal the new observation and keep capture accessible. If an active filter hides it, preserve the filter and offer View Observation. A status explains the outcome without silently clearing the person’s query.
7. **Sync.** Transfer independently of the list row. Show the scope of any failure. A returning person can retry only the failed attachment and understand whether the latest caption is still local.

### One observation across four environments

| Environment | Adaptation | Invariant |
|---|---|---|
| Narrow phone, large text | Stack the caption and metadata. Keep the shutter and confirmation reachable | Same observation ID and notebook |
| Wider iPad with keyboard | Keep the list visible beside review when useful. Route keyboard actions to the focused editor | Cancel leaves the stored record unchanged |
| Mac without a suitable camera | Offer a supported file or photo import route. Use menu and toolbar commands | Imported content has the same draft and permission semantics |
| Offline device returning later | Reopen the local record and expose transfer state | A pending transfer never masquerades as server acknowledgement |

A capability difference can justify a different entry point. The user should still understand what will be saved and who can see it. An always-visible disabled camera on hardware with no route to capture adds little if an import action serves the person better.

### Walk the release candidate through a failure

Start from observation 921 in notebook 7 with two attachments. Set the first transfer to fail and the second to remain paused. Edit the caption to revision 9, then deliver the receipt for 8. Rotate or resize, retry A and immediately navigate away. Reopen offline before the retry completes. Finally reconnect and complete the queued operation.

A pass requires the caption to remain at 9, the older receipt to stay scoped to 8, A to have at most one logical remote copy, B to remain paused, and the notebook to remain discoverable. The status for 9 changes to Synced only after its own required work is acknowledged. Repeat without looking at the screen. If the tester can hear “Retry” without identifying which attachment it affects, the data path may be correct and the interface still unfinished.

This scenario is a proposed test. The two-slot example in §26 exercises the visible retry transition. The persistence, interruption and cross-device assertions require a real implementation or a suitably instrumented integration environment.
