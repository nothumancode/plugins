# Failures, concurrency and performance

Adapt these proposed Field Notes cases to the product’s data, capabilities and user promises. Record actual observations separately.

## SYNC-01 · Reconcile an older receipt and an interrupted retry

**Set-up**

Notebook 7 contains observation 921 at revision 8. Upload A failed, B is paused and the service can withhold receipts.

**Action**

Save caption revision 9, deliver the receipt for 8, resize, retry A and leave. Reopen offline. Reconnect and acknowledge A and the remaining work for 9 in separate steps.

**Expected result**

The caption stays at 9. Receipt 8 clears only its own work. A has one logical remote copy after completion. B remains paused. Revision 9 cannot show Synced before all required acknowledgements.

**Evidence**

Inspect local and remote revision histories, operation IDs, attachment counts and visible state after each receipt.

Related chapters §07, §26, §28, §29.

## RETRY-01 · Retry only Photo A

**Set-up**

Launch the isolated iOS test build with FIELD_NOTES_SCENARIO set to failed-A-paused-B and a successful fake sender.

**Action**

Verify photo.B.paused exists and photo.A.uploaded is absent. Activate the enabled, hittable photo.A.retry button once.

**Expected result**

photo.A.uploaded appears, photo.A.retry disappears and photo.B.paused remains. A separate sender trace contains only A.

**Evidence**

Save XCUIAutomation assertions and the fake sender’s call list. This checks foreground behaviour only.

Related chapters §07, §26, §29.

## PERF-01 · Isolate progress updates during scrolling

**Set-up**

Profile a release-like build on representative hardware with 200 photo rows, one active transfer and equivalent cold and warm cache runs.

**Action**

Scroll the same route while progress advances. Move the active row offscreen, then return and compare with a run where progress is stationary.

**Expected result**

The row displays current progress after reuse. Unrelated rows do not all recompute on each progress event. The comparison identifies any new hitches during the route.

**Evidence**

Retain matching Instruments intervals, SwiftUI update causes, hitch counts, cache condition and the observed row status.

Related chapters §07, §26, §29.

## PRIV-01 · Isolate accounts during an offline handover

**Set-up**

Account A has an indexed observation, a widget, a thumbnail and a queued upload. Account B has no access to A’s notebook.

**Action**

Sign out of A offline. Reconnect, sign into B, open A’s old link and allow the pending transfer to resume if eligible.

**Expected result**

B never sees A’s private content in the restored route, app switcher, results or refreshed widget. The transfer cannot run with B’s identity. Any incomplete sign-out is explicit.

**Evidence**

Use synthetic records. Inspect first frames, result metadata, refreshed timelines and the account associated with each transfer.

Related chapters §02, §12, §13, §14.
