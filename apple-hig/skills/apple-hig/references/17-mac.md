# 17 Mac

A Mac user has two notebooks open. They select three observations in the first, click a caption field in the second and choose Delete. Which object receives that command? The answer depends on focus, selection, window ownership and command validation.

### Match windows to work

Use a primary window for navigation and sustained work. Give people a way to open a comparison in another window when that preserves context. A dedicated task with an independent lifetime, such as an export queue, may deserve an auxiliary window. Properties that follow selection usually belong in an inspector. An export decision blocking just one document belongs in a sheet attached to that window. Apple’s [window guidance](https://developer.apple.com/design/human-interface-guidelines/windows) describes these distinctions.

Choose storage and window semantics together. A database-backed library can use a [WindowGroup](https://developer.apple.com/documentation/swiftui/windowgroup) with independent view state per window. A file people name, move, duplicate and reopen through Finder fits [DocumentGroup](https://developer.apple.com/documentation/swiftui/documentgroup) or an AppKit document architecture. Decide what happens on a failed write, a conflicting external change and closing the final window. Expose the document’s saved state truthfully. An export copy and the live document have different identities.

Keep the standard frame, title and window controls. Support resizing, tiling and [full screen](https://developer.apple.com/design/human-interface-guidelines/going-full-screen). Choose a minimum size by finding the narrowest useful working arrangement. When width contracts, hide a supplementary inspector or collapse columns before forcing an editor below a useful size. Restore sensible geometry if a display disappears. Verify keyboard focus after a panel closes.

### Design the command surface

The [menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) is the durable catalogue of commands. Use standard groups and familiar shortcuts. Use an app-specific menu for a coherent group such as Observation. The toolbar is the working subset. A contextual menu scopes actions to the object under consideration. Use these surfaces to invoke the same operation, with an explicit target and the same validation.

| Situation | Expected command behaviour in Field Notes |
|---|---|
| Insertion point in a caption | Text editing, selection and undo operate inside the editor |
| Three writable observations selected | A batch command identifies its scope and operates once on those three IDs |
| Secondary click on an unselected row | The menu’s visible target and actual target agree. Make any change in the selection clear before applying a batch action |
| Read-only notebook | Editing commands are unavailable through every entry point. Copy and permitted exports remain usable |
| Background window still syncing | Completion updates its status without taking key-window focus or changing the foreground selection |

In SwiftUI, publish a relevant selection or action through a focused value and consume it in the command hierarchy with [FocusedValue](https://developer.apple.com/documentation/swiftui/focusedvalue). Scope scene-wide commands to the scene. Scope commands that should change with the active editor more narrowly. In AppKit, use the responder chain and command validation where appropriate. Resolve the intended IDs when a command starts. If a confirmation returns later, recheck write access and object existence against those IDs before committing.

### Preserve precision across input modes

A compact table can make it easier to scan many records. Use aligned values, discoverable sorting, resizable columns where useful and keyboard selection. Reserve double-click for a predictable default action. Put frequent commands in a [customisable toolbar](https://developer.apple.com/design/human-interface-guidelines/toolbars), keeping them reachable from the menu bar when a person removes their icons. Hover can reveal a helpful explanation, but essential controls need an accessible route independent of hover.

Apple’s [current Mac guidance](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos) also covers touch-capable displays. Retain desktop density and precise pointer behaviour. Enlarge the effective touch area of a fine resize handle or use a control that expands on touch. Check neighbouring handles for ambiguity. On macOS 27, inspect custom mouse tracking loops. AppKit can emulate some mouse events for a finger, while individual direct touches and multifinger interactions require [gesture recognisers](https://developer.apple.com/documentation/appkit/adopting-gesture-recognizers-in-your-app). A successful mouse drag exercises only one input path.

**Acceptance run.** Repeat the two-window Delete scenario with keyboard, menu and contextual actions. Undo in each window, remove a toolbar item, enter full screen and disconnect a secondary display. A correct implementation maintains the document target, leaves unrelated edits intact and provides a reachable exit from each mode.
