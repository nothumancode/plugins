# System surfaces and automation

Adapt these proposed Field Notes cases to the product’s data, capabilities and user promises. Record actual observations separately.

## LIVE-01 · Stop a stale survey countdown

**Set-up**

Start a 30-minute survey with a Live Activity, a controllable clock and a defined stale date.

**Action**

Pause after ten minutes and deliver an older running update. Advance past the stale date without another update, then send a final end event.

**Expected result**

Pause preserves 20 minutes remaining. The older event cannot restart the timer. Stale content identifies its age. Ending the survey stops the active presentation.

**Evidence**

Compare event timestamps and the visible compact, expanded and Lock Screen states where supported, including any retained final state.

Related chapters §07, §13.

## INTENT-01 · Disambiguate a shared shortcut before writing

**Set-up**

Personal and Survey Team each contain a notebook named Marsh. The shortcut can append text to either.

**Action**

Invoke “Add two curlews to Marsh in Field Notes”. Cancel at disambiguation. Retry, choose Survey Team and revoke write access before commit.

**Expected result**

The two destinations are distinguishable. Cancellation creates nothing. Revoked access produces an explanation without redirecting the note or reporting success.

**Evidence**

Capture the offered choices, spoken outcome and the record count in each notebook after both attempts.

Related chapters §12, §14.

## GEN-01 · Discard stale generated text after Stop

**Set-up**

Select six observations. A controllable generation service can emit cumulative snapshots and late events from cancelled requests.

**Action**

Stream two snapshots, stop, start a new draft and deliver a late snapshot from the old request. Change one source before inserting the new draft.

**Expected result**

Cumulative text appears once. The old request cannot overwrite the new draft. The changed source marks the draft out of date. No summary is published automatically.

**Evidence**

Compare request IDs, source revisions, successive displayed text and the notebook’s write and publication history.

Related chapters §07, §15.

## BUY-01 · Resume a purchase after delivery but before finishing

**Set-up**

In StoreKit Testing, use a verified transaction and an isolated grant store. Arrange termination just after recording the grant.

**Action**

Complete the test purchase, terminate before finish(), then relaunch with the transaction listener active.

**Expected result**

The unfinished transaction is handled again without granting twice. Delivery completes, access reflects the entitlement and no additional purchase is requested.

**Evidence**

Compare the transaction ID, grant count, unfinished transactions and visible access before and after relaunch.

Related chapters §07, §24.

## AUDIO-01 · Keep private playback paused after disconnection

**Set-up**

Use a physical device playing a test recording through headphones with remote controls active.

**Action**

Disconnect the headphones. In a separate run, interrupt playback with a call, choose Pause remotely and end the call.

**Expected result**

Disconnection stops private playback without audio spilling to speakers. An explicit Pause survives an interruption. Playback resumes only when requested.

**Evidence**

Compare output route, audible output, player state and the displayed Now Playing controls after each event.

Related chapters §08, §25.
