# 01 Start with the work people need to finish

### Read a request as a change in behaviour

“Add a camera button” leaves the hardest decision open. A photo might create an observation, attach to an existing draft or change a notebook cover. Three identical camera symbols can initiate three different writes. Identify the object, the verb, the destination and the consequence before deciding which control to draw.

For the path-side example, assume the person is looking at *Wetlands*, a specific notebook. Taking a photo should start one new observation in Wetlands. From an open observation, the same camera should attach a photo to that observation. A cancelled capture should leave the notebook and any open text exactly as they were. This gives us a concrete design.

| Where the person is | What they can see and do | Evidence that the implementation works |
|---|---|---|
| Long notebook list | Start an observation from a stable, reachable action without scrolling to the beginning | Scroll to entry 80, change text size, find the action by touch and by its accessible name |
| Capture | See the destination before committing, retake or cancel freely | Cancel with an existing draft and check both the draft and collection count |
| Reviewing a new photo | Identify the notebook, add a caption, save or abandon the draft | Change the selected notebook in another window. The existing draft keeps its intended parent |
| Offline after saving locally | Distinguish local availability from synchronisation | Relaunch offline. The photo and caption reopen. Another device does not claim receipt |
| Back online | See the sync result without losing the current edit | Reconnect during another edit. Only the committed revision receives the acknowledgement |

These are acceptance conditions for this example. An app without local persistence needs a different promise. An honest message in that app might be “Keep this window open until the upload finishes.” A better implementation may be to make drafts durable, but a string change alone cannot do that.

### Eight design principles, eight decisions

Apple’s [design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) provide a way to judge competing solutions. The questions and examples below are applications of those principles.

| Principle | Question that changes the implementation | Application to Field Notes |
|---|---|---|
| Purpose | Which outcome deserves the easiest route? | Make capture available while browsing. Leave export configuration until export |
| Agency | Can someone change course without losing work? | Let them correct the notebook, undo a move and keep writing offline |
| Responsibility | Who bears the cost of a surprising default? | Avoid putting precise wildlife locations on a shared preview |
| Familiarity | What behaviour will people bring from other apps? | Keep Back, Cancel, selection, standard menus and system pickers predictable |
| Flexibility | What changes with the person or surroundings? | Allow text-only capture, keyboard entry, spoken control and narrow windows |
| Simplicity | What can wait without hiding something essential? | Show the observation first. Reveal camera metadata on demand |
| Craft | What small inconsistency will erode confidence? | Keep count, thumbnail, selection and accessible value in step after a move |
| Delight | Where can a small detail add pleasure or relief? | On returning to a long note, reveal the exact paragraph the person was editing |

When principles pull in different directions, look for the consequence that is hardest to repair. Simplicity favours a single Share button. Responsibility favours explaining that a precise location will go with a photograph. A preview of the outgoing copy, with a clearly labelled location option, resolves both needs. Asking for confirmation every time the person opens the share menu imposes a cost before they have chosen to share.

### Separate the kinds of evidence

1. **Platform behaviour.** Framework documentation, SDK availability, entitlements and the running system determine what is possible. Confirm the exact overload and target. A symbol that appears in a new design kit may be unavailable on the oldest supported OS.
2. **Apple design guidance.** Follow the component page, its platform considerations and the relevant accessibility guidance. A recommendation scoped to an iPhone sheet says little about a resizable Mac inspector. Where distribution rules matter, consult the separate [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/).
3. **Product decisions.** Discover whether a change saves immediately, whether a deletion is reversible and who can access the result. Check existing routes, data ownership, undo support, localisation and tests. The same noun can have different permissions in a shared workspace.
4. **Engineering judgement.** The fallback orders, state models, tests and review priorities in this book are proposed ways to deliver those outcomes. Substitute an existing project mechanism when it provides equivalent evidence.

A useful design record can be one sentence. “Opening a result preserves the query because field researchers compare several sightings. Back restores the list and the previously read row, even when new data has arrived.” It carries the reason, the behaviour and a regression case.

### Inspect before extending

Trace one successful path from the root scene to the stored change and back to the rendered view. Then trace its cancellation path. Locate any project components that already implement these semantics. When two controls are visually similar, compare their accessibility trees and action targets before consolidating them. An entire toolbar abstraction may exist to handle older OS releases. An equally common discovery is that a custom background was added to work around a problem the current SDK has fixed.

For an isolated fix, keep the surrounding interaction model intact. For a new feature, reuse the app’s vocabulary and native presentation conventions. For a migration, compare old and new builds using the same data on the same device. Record a specific reason for each custom control, such as “a spectrogram lets a researcher select a time and frequency range in one gesture”. Record how a person can achieve the same selection without that gesture.
