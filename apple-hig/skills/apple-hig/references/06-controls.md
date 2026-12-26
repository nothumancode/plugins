# 06 Controls, forms and writing

### Match the gesture to the promise

The shape of a control tells people when its effect will occur. A switch looks like a setting whose current value can be trusted. A button promises an action. A link promises somewhere to go. If “Upload originals” opens a pricing page when someone flips a switch, it breaks that promise even if the page explains the restriction perfectly.

| What the person intends | Native starting point | Check before shipping |
|---|---|---|
| Perform a command | [Button](https://developer.apple.com/design/human-interface-guidelines/buttons) with a verb or familiar labelled symbol | Focus, pressed feedback, repeated activation and unavailable state |
| Change one binary property | [Toggle](https://developer.apple.com/design/human-interface-guidelines/toggles) | The displayed value matches the actual setting after failure or relaunch |
| Choose one of a few closely related views | [Segmented control](https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | The selected value stays obvious, and translated labels fit |
| Choose a value from an ordered set | [Picker](https://developer.apple.com/design/human-interface-guidelines/pickers), menu or selection list | The current value is visible. Long sets support finding and comparing choices |
| Choose an approximate amount with immediate feedback | [Slider](https://developer.apple.com/design/human-interface-guidelines/sliders) | Endpoints and units are clear. A non-drag alternative exists |
| Change a count precisely | [Stepper](https://developer.apple.com/design/human-interface-guidelines/steppers) with visible value and direct entry for large jumps | Bounds, step, repeat and invalid input agree |
| Read a current value within a range | [Gauge](https://developer.apple.com/design/human-interface-guidelines/gauges) | Include the value, units and relevant limits. A measurement differs from task progress |
| Reveal optional information in place | [Disclosure control](https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | Expansion state is exposed. An error inside a collapsed section is discoverable |
| Read or edit a named property | [LabeledContent](https://developer.apple.com/documentation/swiftui/labeledcontent) or a platform form row | The name remains associated when label and value stack |
| Edit several independent values | [Form](https://developer.apple.com/documentation/swiftui/form) or grouped settings | The person can tell whether changes apply immediately or on Save |

Use one meaning within a segmented control. Mixing a persistent selection, an unrelated command and a link makes the highlighted state ambiguous. On iPhone and iPad, reserve the switch style for list rows and consider a toggle-style button elsewhere. On a Mac, independent choices often read naturally as checkboxes. For a mixed selection, expose the mixed state and define what the first activation will apply. Treat unknown, loading and off as separate values.

### Make a button feel finished

Pick a concise label that predicts the result. “Add Photo” explains more than an unfamiliar icon. “Save Copy” and “Replace Original” justify their extra words. Style can distinguish a preferred action from alternatives of the same size. Several equally prominent filled buttons leave the reader to decide which one the design meant to prioritise. Avoid making an irreversible action the convenient primary button. Review the specific alert conventions in §03.

Start with the platform button even for a highly branded treatment. A custom button style can change drawing while preserving activation semantics. Check idle, highlighted, focused, hovered, selected when applicable, unavailable and in-progress states. Disabled content must remain understandable when it explains a limit. If someone cannot infer why they cannot continue, place a reason or a route to resolution nearby. A hover-only explanation fails on touch and for many keyboard users.

During a slow command, acknowledge activation immediately. Keep the button’s footprint stable, replace repeated submissions with an in-progress state and make the outcome perceivable. A spinner can fit where a small icon was, but removing the whole label may leave the operation unnamed. Retain an accessible name or an explicit status. Avoid making the whole window inert for a single row’s upload.

### Give entry a forgiving intermediate state

Follow Apple’s [data-entry](https://developer.apple.com/design/human-interface-guidelines/entering-data) and [text field](https://developer.apple.com/design/human-interface-guidelines/text-fields) guidance. Ask for information once. Reuse a value the person intentionally supplied when its purpose is still clear. A suggestion can save effort without silently committing an uncertain guess. Use established pickers for dates, times, files and colours. For a frequently repeated entry, make the common case quick and correction inexpensive.

A useful form distinguishes five things.

- **Label.** “Distance” remains visible when the field is filled. An example such as “1.5” can supplement it in an appropriate locale.
- **Editing buffer.** The exact characters typed, pasted, dictated or composed belong to the editor until interpretation is safe.
- **Parsed value.** “1,5” can be a valid decimal under the selected region. A trailing separator can be an unfinished value. Preserve it while editing.
- **Domain constraints.** A distance can be validly formatted yet outside the supported range. A notebook can have a valid name that is already taken.
- **Committed value.** The app knows the value has been accepted by the relevant store. Remote validation may still be pending. Reflect that distinction in the status.

For the distance field, offer the appropriate keyboard while continuing to accept paste and hardware input. Show the unit beside it. A minus sign alone during entry is incomplete. A negative distance on submission deserves “Enter a distance of zero or more.” Avoid clearing the field, resetting the caret on every keystroke or turning a failed parse into zero. Format at a natural boundary such as commit. Use a typed [SwiftUI text field](https://developer.apple.com/documentation/swiftui/textfield) when its editing and invalid-value behaviour fit the product. A separate string buffer is often clearer when partial input matters.

Validate locally as the value becomes meaningful. For expensive validation, identify the exact revision checked. If a name is changed while a uniqueness request is in flight, discard the old response. At submission, reveal errors inline, expand collapsed groups and bring the first actionable error into view. Retain valid values. If a field cannot be edited because of account permissions, explain the route to permission rather than asking the person to retype it.

**A time example.** A recording reminder at 08:00 every morning and a single observation captured at 08:00 have different meanings. The reminder may follow the traveller’s local clock. The observation has a fixed instant. Show the relevant zone when confusion is likely, define what happens to repeated or skipped local times, and test an actual clock change. A beautiful date picker can still create a reminder one hour late.

### Put settings where the effect is understood

Keep frequent choices near their effect. An order control belongs in the notebook. Default units may belong in [Settings](https://developer.apple.com/design/human-interface-guidelines/settings). Choose sensible defaults and respect system preferences. Explain whether a change applies to this document, this device, the entire account or future records. With sync disabled, “Store originals on this Mac” and “Delete originals from all devices” require dramatically different decisions.

Use contextual [help](https://developer.apple.com/design/human-interface-guidelines/offering-help) when the concept is unfamiliar. Give a concrete consequence or miniature example. Keep the same terms in the interface, keyboard shortcut list, documentation and spoken labels. A tip should disappear once its purpose is served, with durable information still available through help.

### Make every sentence earn its interruption

Apple’s [writing guidance](https://developer.apple.com/design/human-interface-guidelines/writing) connects voice, hierarchy and action. Lead with what matters in this moment. Use one name for an object across the interface. Reserve humour for low-stakes moments. Describe outcomes without blaming the person or inventing a cause.

| Vague copy | Better copy when the facts support it | Why the change matters |
|---|---|---|
| Something went wrong | Your note is saved here. The photo couldn’t upload. | Separates preserved work from failed work |
| Retry | Retry Photo Upload | Distinguishes the action when several operations failed |
| Empty | No observations in Wetlands | Identifies the current scope |
| Permission denied | Allow camera access in Settings to take a photo. | States the consequence. Offer a permitted alternative nearby |
| Remove | Remove from Notebook | Distinguishes detaching from deleting an original |
| Success! | Shared with Priya as a viewer | Confirms the recipient and access level when known |
| Please wait… | Preparing 12 photos | Sets an expectation without a fabricated countdown |

A message like “Shared with Priya” is correct only after the service confirms the grant. If it queued an invitation, say “Invitation waiting to send.” This is where interaction design meets the data model.
