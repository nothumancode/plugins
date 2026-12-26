# 22 Documents, sharing and collaboration

“Send Maya the Wetlands notebook” has two plausible outcomes. Maya might receive a fixed copy suitable for a report. Or she might see the notebook change every time a researcher adds an observation. The distinction affects what she can do, what the owner can take back and whether a future photograph becomes visible to someone outside the team.

### Give each operation an explicit meaning

| Operation | What the person can reasonably expect | What to verify |
|---|---|---|
| Open in place | Edits go back to the selected file | Rename the file externally, save and reopen from Files or Finder |
| Import a copy | Field Notes owns a new, independent item | Move the source offline. The imported file and its attachments still open |
| Export a report | A snapshot goes to a chosen destination | Open the exported file in another app. Check its name, format, omissions and content |
| Move | The item changes location | Check the destination and any change in inherited access before removing the source |
| Collaborate | Authorised people share an evolving object | Test a new edit from another account, then change that account’s permission |

Follow the platform’s [file-management conventions](https://developer.apple.com/design/human-interface-guidelines/file-management). Use the document browser or system picker for file-based workflows. Limit the picker to types the operation supports. Offer Quick Look when inspection is sufficient. On Mac, preserve familiar New, Open and Save behaviour and let the person choose a name, format and destination where relevant. Warn if a conversion drops editable layers, attachment detail or annotations.

A picker URL can refer to a cloud item outside the app container. Follow the API’s [security-scoped access rules](https://developer.apple.com/documentation/uikit/providing-access-to-directories). Balance successful access with a matching release after the actual asynchronous read finishes. Coordinate external reads and writes through the document or file coordination APIs. For an import, copy the required bytes into durable storage before showing success. Test offline access from a fresh launch after the original provider is unavailable.

### Distinguish saving, syncing and publishing

Keep a revision identifier with each pending write. Suppose Field Notes snapshots revision 17, the person types revision 18, then the write of 17 finishes. A completion handler that clears a single dirty flag can lose revision 18. Record exactly which revision reached local storage. Separately track which revision reached the shared store. Surface a discrepancy when it matters, for example **Saved on this iPad · Waiting for connection** before a handover.

One framework detail changes the design of an editor. With SwiftUI’s [WritableDocument](https://developer.apple.com/documentation/swiftui/writabledocument) on supported 27-series systems, registered undo actions trigger autosave detection. Register user edits with the environment’s undo manager. Capture a consistent snapshot on the main actor and let the writer perform coordinated work in the background. Check the actual document architecture before applying this rule elsewhere.

For [iCloud conflicts](https://developer.apple.com/design/human-interface-guidelines/icloud), compare both edits with their common base if available. A changed caption and an independently added photograph may merge cleanly. Two incompatible changes to the same count need review. Show the old value and both proposed values with useful context. A precise time alone rarely tells someone which count was correct. If one person deleted the record while another edited it, make recovery explicit and respect current access rights. In a [UIDocument](https://developer.apple.com/documentation/uikit/uidocument) workflow, inspect unresolved file versions and preserve the chosen result before marking the conflict resolved.

Distinguish **Remove Download** from **Delete from iCloud** when those actions exist. The latter can remove the document across devices. Apple recommends explaining the scope and asking for confirmation. In a shared notebook, also distinguish leaving a collaboration from the owner ending it for everyone.

### Make a drop predictable and reversible

Apple’s [drag and drop guidance](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop) starts with moves inside one container and copies between containers. Field Notes can reorder photos in one observation and copy a photo into a different observation. Preview the destination, indicate whether a copy will result, allow edge scrolling and honour Option at drop time where supported. Provide equivalent Move, Copy and Reorder commands for people who cannot drag.

With [Transferable](https://developer.apple.com/documentation/swiftui/adopting-drag-and-drop-using-swiftui), offer the richest appropriate representation first, then interoperable fallbacks. Review each exported representation for private content. A flattened image can be safe to send while the native observation contains hidden notes. Keep a multi-item selection together and preserve order even when transfers finish out of order. A failed transfer should identify the affected items, leave originals recoverable and let the person retry without duplicating successes.

Group one deliberate rearrangement into one [undo operation](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo). Use [UndoManager](https://developer.apple.com/documentation/Foundation/UndoManager) to name the action, such as **Move Photos**, and reveal the effect when reversed. If another participant has since added a photo, reversing the local move should preserve that addition. Restoring the entire old array would erase someone else’s work. Resolve by stable IDs and revalidate the inverse when the shared state has changed.

### Keep the audience visible

Use the system [sharing and collaboration interface](https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing) to distinguish **Send Copy** and **Collaborate** where supported. Summarise permissions in ordinary language, such as “Only invited people can view”. Keep the collaboration control discoverable beside Share after sharing begins. With [CloudKit shared records](https://developer.apple.com/documentation/cloudkit/shared-records), verify whether the share includes a record hierarchy or an entire zone. Check which future additions inherit access.

**Acceptance run.** Export a copy with location omitted. Inspect the file, image metadata, filename, embedded map, preview and alternate representations. Then invite a view-only participant to the live notebook, add a photograph, revoke access and reconnect their previously offline device. Verify that new reads and writes respect the current permissions. Explain any retention of local data accurately. Revocation cannot recall a file already sent as a copy.
