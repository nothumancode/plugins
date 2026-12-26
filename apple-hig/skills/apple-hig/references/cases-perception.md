# Visual and input accessibility

Adapt these proposed Field Notes cases to the product’s data, capabilities and user promises. Record actual observations separately.

## GLASS-01 · Read controls over changing photographs

**Set-up**

Use an image viewer with a floating toolbar, bright and dark test photos, and a supported runtime with material preferences.

**Action**

Scroll both images behind the controls in light and dark appearances. Repeat with Increase Contrast and Reduce Transparency, then focus each control.

**Expected result**

Names, selection and focus remain distinguishable at the brightest and darkest positions. The photo stays visible without two layers of dimming.

**Evidence**

Capture matched frames and rendered contrast readings for each setting. Identify any obscured or ambiguous control.

Related chapters §04, §05, §09.

## FORM-01 · Keep a partial localised decimal editable

**Set-up**

Set a decimal-comma region. Open a distance field that accepts nonnegative values and shows its unit.

**Action**

Type “1,”, pause, complete “1,5” and submit. Reopen, paste “-1”, submit and correct it to “2,5”.

**Expected result**

The partial separator and caret survive typing. The first commit stores 1.5 units. The negative entry stays editable with an error. Correction stores 2.5 units.

**Evidence**

Compare the editing buffer, error focus and persisted values after each submission.

Related chapters §06, §10, §11.

## MOTION-01 · Interrupt a photo transition

**Set-up**

Open a notebook in two windows with a shared observation and an animated thumbnail transition.

**Action**

Open, reverse and reopen the photo quickly. Resize during presentation and delete the source in the second window. Repeat with Reduce Motion.

**Expected result**

The first window offers a valid exit or recovery path. No invisible layer intercepts taps. The reduced-motion run avoids large zooms and retains the same destination semantics.

**Evidence**

Record the transition and attempt a neighbouring action after it ends. Compare active routes and focus.

Related chapters §02, §08, §16.

## AX-01 · Recover an upload using VoiceOver alone

**Set-up**

Run the failed-A-paused-B fixture on an iPhone with VoiceOver enabled. The fake service accepts the retry for A.

**Action**

Without looking at the screen, find the failed attachment on Heron at East Pool, retry it and inspect both statuses.

**Expected result**

The action identifies Photo A. Uploaded is associated with A, Paused with B. Focus remains useful when the Retry button disappears.

**Evidence**

Record spoken labels, values, focus order and any step that needed sight. Keep the automated audit result separate.

Related chapters §09, §26, §29.

## TYPE-01 · Reflow a mixed-script notebook while reading

**Set-up**

Use an Arabic interface, a long English observation, ordered photos and a timestamp on a narrow supported device.

**Action**

Increase text size while the detail remains open. Narrow the view across the heading’s layout transition and follow Back.

**Expected result**

The timestamp moves below the title when necessary. The English paragraph keeps natural alignment. The ordered strip and Back follow interface direction. Image pixels and digit order remain intact.

**Evidence**

Capture both sides of the width transition, the largest supported size and the reading order.

Related chapters §04, §09, §10.

## INPUT-01 · Recover a multiline draft across keyboard changes

**Set-up**

Use an iPad window, a long draft for observation 921, a hardware keyboard and a service that fails the first save.

**Action**

Place the caret on the final line, reverse an interactive keyboard dismissal, resize, attach the hardware keyboard and save. Correct the draft and retry by keyboard.

**Expected result**

The caret and last line remain reachable. The error identifies the failed save. Keyboard-only correction and retry commit one edit to 921.

**Evidence**

Record the visible caret, focus sequence, final stored text and write count.

Related chapters §04, §06, §11, §16.
