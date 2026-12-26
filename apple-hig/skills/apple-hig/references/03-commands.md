# 03 Commands, sheets and decisions

### Give each command a target

A command has a verb, a target, conditions under which it works and an effect. “Move” in a toolbar may operate on the selection. “Move” in a context menu may operate on the item under the pointer. With three selected rows and a secondary click on a fourth, resolve the target according to the platform’s selection behaviour, then make the scope visible before any consequential change. Use “Move 3 Observations…” when a destination is still required.

Connect toolbar items, menus, keyboard equivalents, swipe actions and accessible actions to the same validation and mutation. Revalidate at execution if permissions or selection can change while a menu is open. One place to compute availability prevents a stale shortcut from mutating an object that the toolbar correctly treats as read-only.

[Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars) reward prioritisation. Keep frequent, contextual actions visible. Group related verbs by proximity, reserve emphasis for the action someone is likely to need and move secondary commands into More. Preserve platform placements for Back, confirmation and cancellation. In customisable toolbars supply a useful initial set and a route to commands even after people remove an item. Test the narrowest width with long translated labels and a long title.

**An example toolbar.** In the observation editor, leave Back or sidebar disclosure at the leading edge. Let the title name the current observation. Group related annotation tools together, reserve a trailing position for the primary completion action and offer less frequent operations in More. In a horizontal toolbar, Apple generally recommends at most three groups and one primary action. Choose familiar symbols with accessible titles. When the system already supplies a surrounding shape, extra circle outlines around each glyph can give the impression of nested buttons. If two groups collapse in a narrow window, keep the action that finishes the task reachable.

### The difference between a menu and an interruption

| Situation | Appropriate surface | Behaviour on exit |
|---|---|---|
| Pick a familiar operation such as Sort or Duplicate | [Menu](https://developer.apple.com/design/human-interface-guidelines/menus) | Execute or change selection in place |
| Act on a specific row or selected text | [Context menu](https://developer.apple.com/design/human-interface-guidelines/context-menus) | Leave another discoverable route to the same command |
| Adjust a small setting while inspecting content | Anchored [popover](https://developer.apple.com/design/human-interface-guidelines/popovers) or inspector | Preserve applied work if the nonmodal popover closes |
| Choose among consequences of an action just initiated | [Action sheet](https://developer.apple.com/design/human-interface-guidelines/action-sheets) or appropriate confirmation dialog | Return safely to the initiating context on cancellation |
| Complete a bounded related task | [Sheet](https://developer.apple.com/design/human-interface-guidelines/sheets) | Apply, cancel or otherwise leave with an explicit account of changes |
| Resolve important information that blocks safe progress | [Alert](https://developer.apple.com/design/human-interface-guidelines/alerts) | Each button states its consequence |
| Sustain a separate, in-depth activity | Full-screen experience or another window where appropriate | Give a clear way to return, preserving the previous task |

Regular menus can teach what is possible by dimming temporarily unavailable commands. Context menus benefit from omitting irrelevant or unavailable items. Keep submenus shallow. Use icons where they aid recognition, such as Share, and omit decorative icons beside every day of the week. In English menus use the platform’s title-style capitalisation and the ellipsis character when the command needs more input to complete. “Rename…” invites a name. “Show Inspector” completes its work by revealing the inspector.

### Model dismissal as a data decision

[Modality](https://developer.apple.com/design/human-interface-guidelines/modality) temporarily restricts other work. A user who only wants to check a photograph while editing benefits from a nonmodal comparison or preview. Moving eight observations into a chosen notebook is a bounded transaction and can justify a sheet. Keep one task in the presentation. A subsidiary step can push within it. Avoid repeatedly stacking sheets from the main surface.

For a single-view iPhone or iPad sheet, use leading cancellation and trailing confirmation in the top toolbar. Give Done a way out. In a multi-step sheet use Cancel at the start and Back within the sequence, with confirmation available when valid. Avoid presenting Back, Cancel and Done together. A specific verb such as Move can describe a consequential final step better than Done. Let semantic placements and standard controls adapt to locale and platform. A Mac sheet belongs to its parent window. Other windows remain usable.

| Editor state | Ask to dismiss | Press Save | If interrupted |
|---|---|---|---|
| Unchanged | Close immediately | Avoid an unnecessary write | Restore context if relevant |
| Changed, local draft only | Offer Discard Changes and Cancel, or an explicit keep-draft route | Validate and commit once | Recover the draft subject to the product’s privacy rules |
| Committing | Permit safe background completion or explain what is still pending | Coalesce repeated activation | Reconcile the operation before claiming it failed |
| Failed to save | Preserve edits and offer the same exit choices | Retry the intended write | Preserve a recoverable copy when possible |
| Saved locally, sync pending | Close without warning that local edits will be lost | Indicate the actual remaining sync work | Resume transfer independently of the view |

Keep swipe dismissal working when it is safe. On a dirty editor a swipe, Cancel, Escape and a window close request need equivalent protection. UIKit’s [adaptive presentation delegate](https://developer.apple.com/documentation/uikit/uiadaptivepresentationcontrollerdelegate) can distinguish whether a dismissal is allowed from an attempted dismissal. In SwiftUI, disabling interactive dismissal alone leaves the user without that explanation. Use an explicit cancellation route and a supported attempt handler where needed. Read the [dismiss action](https://developer.apple.com/documentation/swiftui/environmentvalues/dismiss) inside the presented content. A parent’s action may dismiss the wrong level.

A resizable sheet should have a useful collapsed purpose. A map remains visible while someone browses nearby places. Provide a grabber, let the sheet expand and test a focused field at large text sizes. Skip the small detent if it leaves no room to understand or operate the task. On iPad consider a page or form sheet, or use a popover with an appropriate live anchor for a small local choice.

### Write the interruption last

Suppose someone closes an unsaved drawing. “Are you sure?” makes them reconstruct the danger. “Discard changes to Wetlands?” identifies the loss. Add “The three annotations you added will be removed” if that information is available. For a dirty sheet on iPhone, present the discard choice in a confirmation dialog with Discard Changes and Cancel. Mark the destructive option accordingly. On visionOS, which lacks action sheets, choose an appropriate supported presentation. In an alert, title the cancelling action Cancel and avoid making it the default. Avoid an interrupting success alert after routine persistence or deletion that Undo can repair.

Apple distinguishes an unexpected destructive option in an alert from a confirmation of a destructive action someone deliberately initiated. For example, its alert guidance treats a requested Empty Trash confirmation differently from an unexpected loss offered during close. Follow the relevant component’s conventions for the destructive role and default action. Check what Return and Escape actually do. Colour alone cannot carry the consequence.
