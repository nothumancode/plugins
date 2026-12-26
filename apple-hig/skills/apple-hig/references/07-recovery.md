# 07 Loading, failure and recovery

### Keep the useful part of the screen alive

[Launch](https://developer.apple.com/design/human-interface-guidelines/launching) into a stable structure. During [loading](https://developer.apple.com/design/human-interface-guidelines/loading), let the person read or act on available content wherever safe. A brief delay may need no indicator beyond the pressed state. A long operation needs a stable place to monitor it and a clear account of what can happen while it runs.

The easiest way to mislead someone is to render an empty array without knowing why it is empty. Use an explicit state for the first load. A successful empty response, a failed first request, an unselected detail column and a search with no matches have different remedies. A standard [ContentUnavailableView](https://developer.apple.com/documentation/swiftui/contentunavailableview) can provide an appropriate label, explanation and action. Do not replace readable content with it during an ordinary refresh.

| Situation | People should see | A useful operation |
|---|---|---|
| First load, no local data | Identifiable destination and honest activity | Leave or cancel if appropriate |
| Never populated | Why the collection is empty | Create the first observation or import one |
| All items filtered out | Current filter and scope | Clear the filter without losing the notebook |
| No selected item | How to choose an item in the visible list | Select by keyboard, touch or pointer |
| Refreshing a cached result | Existing data and a quiet indication of refresh | Continue reading and scrolling |
| Refresh failed with cached data | Last known content with its age if consequential | Retry the refresh |
| Offline without a local copy | What needs a connection and what remains available | Browse downloaded items |
| Access revoked | A safe explanation with sensitive content removed | Switch account or request access where supported |
| Partial operation | Counts and identities of failures alongside successes | Retry failed items or inspect details |
| Unknown outcome after interruption | “Checking whether the upload finished” | Reconcile before repeating the write |

A single enum for the whole screen soon becomes unwieldy. Keep independent facts separate. A collection can be nonempty, refreshing and showing a failed upload at once. An invalid combination such as “saved remotely” for an unacknowledged revision should be impossible in the model or explicitly rejected at its boundary.

### Pick a feedback channel by consequence

Apple’s [feedback guidance](https://developer.apple.com/design/human-interface-guidelines/feedback) favours the context in which an action occurred. A favourite icon can update in place. A file transfer may deserve a row and a summary in its parent. A warning that only matters during export belongs in the export flow. An interruption is justified when proceeding safely requires an immediate choice. A transient banner is a poor sole record of a failed upload, an accessibility-critical instruction or the only opportunity to recover important work.

For [progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators), measure real units. Report “3 of 12 photos” if counting files, and avoid implying a quarter of the time has passed when one large video dominates the transfer. On macOS a progress bar can move from indeterminate to determinate when the total becomes known. Keep the same form and location. Replacing a small spinner with a wide bar can move nearby controls. If no reliable estimate exists, state the phase. “Finalising” should correspond to real remaining work.

Differentiate Stop, Pause, Cancel and Hide. Pause promises resumability. Cancel should define what happens to already completed items. Hide lets work continue. If an operation cannot safely stop after a commit point, change the available actions and explain what is happening. A task that will end with the view must never be described as continuing in the background.

### Avoid false success under concurrency

Consider a person who edits a caption while a photo is uploading. A single green tick for the entire observation can claim that both changes have reached the server when only the photo has. An engineering pattern for this case is to give each independently saved object a local revision, record the last acknowledged revision and associate a write with an operation identifier.

1. Persist revision 8 locally and queue its transfer. The visible state is “Saved on this device”.
2. The person changes the caption. Persist revision 9 without discarding the in-flight identity of 8.
3. The response for 8 arrives. Record what was acknowledged, leave revision 9 pending and keep its text visible.
4. A request for 9 times out. If the service may have committed it, query its disposition or retry using the same supported idempotency key. A new arbitrary identifier cannot deduplicate an earlier write.
5. Only report the current version as synced when the relevant acknowledgement and attachment state justify it. Detect remote divergence separately. Revision numbers only order changes within a defined history.

The UI should survive a slower server, repeated taps and navigation away from the screen. Suppressing a second tap improves feedback. Storage-level uniqueness or a service contract is what prevents duplicate records across retries and relaunches. If the backend cannot resolve ambiguity, disclose uncertainty and offer a way to inspect the destination before submitting again.

### Use reversibility to reduce interruption

[Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo) should follow the units of work people recognise. “Undo Move 12 Observations” is a better step than twelve row updates followed by a change to a counter. Group a continuous slider drag as one adjustment. Respect the window, document or active text editor that owns the operation. Use [UndoManager](https://developer.apple.com/documentation/foundation/undomanager) where suitable, with meaningful action names and matching redo behaviour.

Define what undo can actually restore. Moving a record back may be possible. Revoking an invitation cannot erase a downloaded copy. When another person has edited a shared record, apply a scoped inverse or show a conflict instead of overwriting their work with an old snapshot. After undo, reveal the result if it would otherwise be offscreen. Restore a sensible selection. Retain enough history for the promised recovery period and make any expiry clear before somebody relies on it.
