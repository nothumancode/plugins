# 30 Diagnosing an interface that feels wrong

### Reproduce the symptom before choosing a remedy

An interface can look convincingly native while doing something unexpected. Record the smallest sequence that reveals the problem, including input method, data condition and window size. The first place to look in this table is a hypothesis. Verify it before changing code.

| Symptom | Investigate first | Discriminating check |
|---|---|---|
| Back leads to another copy of the same detail | Restored selection and an independently appended path | Open a deep link twice, then collapse and expand. Count actual route identities. §02 |
| A tab loses a half-written entry | Draft owned by a transient branch or shared root stack | Switch tabs without terminating the app, then compare with a cold restore. §02, §26 |
| A new window follows the selection in the old one | Scene state stored in a shared model | Select different notebooks in two windows and compare edits with selections. §17 |
| Type an exact title, see unrelated results | Stale response or a hidden filter | Log only request revisions and scopes. Resolve previous queries last. §02 |
| A sheet refuses a swipe and gives no reason | Blanket dismissal prevention | Try a clean draft, dirty draft, Escape and Cancel independently. §03, §27 |
| Discard leaves the original edited | Direct binding from a transactional editor to stored data | Inspect the stored version before Save. §06, §26 |
| Menu and shortcut affect different records | Mismatched responder or cached selection | Repeat in a second window while editing text. §11, §17 |
| The last row is visible but cannot be tapped | Transparent overlay, too-large hit region or stale geometry | Compare hit testing and accessibility frames with the composer hidden. §04, §11 |
| Large type grows inside a fixed-height row | Ancestor constraint, line limit or cached measurement | Inspect the first enclosing view that stops getting taller. §10 |
| A chip fits English and clips German | Forced equal widths or a compressed first candidate | Compare a wrapping candidate at the same proposed width. §04 |
| Text disappears above one photograph | Contrast judged on an empty canvas | Scroll the brightest and darkest areas beneath the same label. §05 |
| Custom buttons appear joined at rest | Glass container merge distance or double material | Compare spacing between the shapes with the container threshold. §05 |
| A button reacts to touch but has no keyboard action | Tap gesture attached to a drawing | Replace it temporarily with a labelled button and compare roles. §06, §09 |
| VoiceOver says “Retry” three times | Missing target identity or repeated representation | Navigate by buttons alone and identify each intended object. §09 |
| An announcement interrupts every character | Status sent for every update or automatic focus transfer | Keep typing during a slow upload and record speech order. §09 |
| Keyboard appears with an empty band above it | Host and child both adjusting the same edge | Inspect the local safe area and keyboard intersection separately. §11 |
| A Japanese word changes before confirmation | Formatter rewriting marked text | Enter the same phrase through composition, then paste. §11 |
| Imported thumbnails jump between rows | Late work addressed by index or by a reused cell | Delay one decode, reorder and compare the visible and requested IDs. §04 |
| A spinner persists after leaving and returning | Task cancelled with view or terminal state dropped | Observe the service outcome separately from the mounted view. §07, §26 |
| “Synced” appears after editing offline | Receipt applied to an aggregate Boolean | Deliver receipt 8 while revision 9 is pending. §07 |
| Two copies appear after one retry | New operation per attempt without reconciliation | Commit, discard the response, relaunch and repeat. Verify the server count. §07 |
| Search still exposes a revoked item | Index, snapshot or shortcut did not receive the access change | Revoke, wait for propagation and open from outside the app. §12–14 |
| Notification opens the wrong account | Route assumes the foreground identity | Receive in A, change to B and tap without revealing A’s data. §12–14 |
| Generated content overwrites a manual edit | Preview was tied to an obsolete revision | Change the source while generation runs, then accept the preview. §15 |
| Watch displays a private note at rest | Always On content shares the active display policy | Lower the wrist during the sensitive state. §18 |
| TV focus skips the last item | Offscreen region or invalid preferred focus | Move there from each adjacent direction and return after playback. §19 |
| Spatial controls are hard to acquire | Dense targets, unclear depth or hover-only identification | Select adjacent targets repeatedly with different supported inputs. §20 |
| A chart reports an improvement after a missed survey | Missing data mapped to zero or unequal sampling effort | Recompute with the known dataset and expose the denominator. §23 |
| A paid account sees another purchase offer | Entitlement loading treated as unavailable | Delay entitlement resolution and restore on a second device. §24 |
| Scrolling stalls when transfers update | Main-thread decoding or broad state dependencies | Isolate transfer updates, then cold image decoding, in Instruments. §29 |

### Decide whether the remaining defect blocks release

A useful ordering puts irreversible harm first. It is an engineering triage practice. Apple’s review and distribution rules apply independently.

- **Protect stored work, privacy and physical safety.** A lost draft, an incorrect charge, disclosure to another account or unsafe driving interaction demands a fix or a narrower feature before exposure.
- **Protect the ability to finish.** An unreachable Save button, trapped keyboard focus or a gesture-only essential operation blocks a task for the affected person even when another input succeeds.
- **Restore predictability.** An unexpected return route, ambiguous selection or misleading progress message can cause retries and mistakes. Reassess severity when those mistakes have lasting consequences.
- **Polish in context.** Refine rhythm, alignment, transitions and feedback once the underlying operation is dependable. A colour or animation issue moves up the list when it impairs perception or comfort.

### An example of a useful review finding

> **The most recent caption can appear synced before it has left the device.** In the example scenario, save revision 8, change the caption to create revision 9 while offline, then release the delayed receipt for 8. The header changes to Synced. The service still holds 8. Someone could delete the local copy in good faith. Derive the label from the acknowledged revision and outstanding attachments. Repeat the sequence, then acknowledge 9 and verify that the label changes only at that point.

This is a fictional finding. Its value comes from connecting the visible symptom to its consequence, naming a way to reproduce it and defining a bounded verification. “Make this more Apple-like” would leave all three decisions unresolved.
