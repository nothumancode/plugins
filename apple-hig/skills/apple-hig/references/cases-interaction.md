# Navigation, creation and dismissal

Adapt these proposed Field Notes cases to the product’s data, capabilities and user promises. Record actual observations separately.

## CAP-01 · Cancel a capture without creating a record

**Set-up**

Open Wetlands, notebook 7, with 100 observations, camera access granted and an unfinished caption on observation 921.

**Action**

From row 80, start a new observation and cancel at review. Then open 921, choose Add Photo and cancel again.

**Expected result**

Capture is reachable without returning to the first row. The count remains 100. Observation 921 retains its caption and original attachments.

**Evidence**

Compare record IDs, draft text and attachment IDs before and after both cancellations. Record where the camera command was available.

Related chapters §01, §12, §28.

## NAV-01 · Collapse and expand the same selection

**Set-up**

In a wide window, select observation 921 in notebook 7 and open its photo viewer.

**Action**

Narrow the window until the columns collapse. Go Back exactly once, then widen it again.

**Expected result**

The viewer closes. Observation 921 is selected and visible in notebook 7 with no duplicate detail or new window.

**Evidence**

Record the window count, selected IDs and destination after each transition.

Related chapters §02, §04, §16.

## NAV-02 · Reject a late search result from a wider scope

**Set-up**

A global search for “heron” includes a match outside Wetlands. A controllable search service can delay each request.

**Action**

Start the global search, narrow it to notebook 7 without changing the text and deliver the scoped result first. Deliver the global result last, open 921 and return.

**Expected result**

Only matches from notebook 7 remain. Back restores the query, scope and previously opened row.

**Evidence**

Capture request scopes and completion order alongside visible result IDs and the restored position.

Related chapters §02, §07, §26.

## SHEET-01 · Protect a dirty editor on every exit path

**Set-up**

Present the iOS annotation sheet for Wetlands with three unsaved annotations. Retain the dismissal delegate.

**Action**

Attempt a swipe dismissal twice. Choose Cancel in the confirmation dialog to keep editing. Use the sheet’s Cancel button, then confirm Discard Changes. Reopen and dismiss the unchanged sheet.

**Expected result**

There is one decision at a time. Cancelling the discard preserves all three marks. Discard removes only those edits. An unchanged sheet closes without writing or asking.

**Evidence**

Record prompt count, annotation IDs, write count and return focus for each dismissal.

Related chapters §03, §27.

## CAP-02 · Recover from disk-full during explicit Save

**Set-up**

Open a filtered Wetlands list, capture a new observation that falls outside the filter and enter “two juveniles”. Configure the first local write to fail for lack of space.

**Action**

Press Save twice during the delayed write. Restore available space, retry once and use View Observation from the filtered list.

**Expected result**

Failure keeps the photo and caption editable with an accurate error. One recoverable record is created after retry. The filter stays active and View Observation reaches that record.

**Evidence**

Compare local records and attachment bytes, visible error, active filter and the identity reached by the confirmation action.

Related chapters §01, §03, §07, §28.
