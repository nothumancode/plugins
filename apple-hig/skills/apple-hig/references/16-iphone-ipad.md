# 16 iPhone and iPad

A person opens an observation, starts annotating a photograph and narrows the window. Which part survives? The photograph, the unfinished annotation and the tool in use all belong to the task. The presence of a sidebar belongs to the layout. Keeping those two kinds of state separate solves more adaptation problems than maintaining a list of device sizes.

### Decide what earns space

On [iPhone](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios), favour an obvious route to the next action. During capture, that may be the shutter. During review, it may be adding a caption. A permanent floating capture control that obscures the last line of an editor is a poor trade even if capture is the app’s most frequent action. Keep everyday actions comfortable to reach, preserve system Back behaviour, and offer a visible path to actions available by swiping a row.

On [iPad](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados), ask which two things the person needs to see at once. A field researcher compares neighbouring observations while editing. That argues for a selectable list beside the editor. A person reviewing a single photograph needs the image area more than the list. Let them hide the list and rediscover it. An extra column containing a larger version of the selected thumbnail earns little.

| Available space and intent | Useful arrangement | State to retain |
|---|---|---|
| Narrow, finding a record | Notebook → observations → observation in a stack | Selected IDs, query, list position and route |
| Wide, comparing records | Notebook sidebar, observation list and detail where they fit | Independent scroll position and selection for each column |
| Narrowed during an edit | Current editor with Back to its parent | Draft, caret where feasible, pending attachments and undo history |
| Wide, correcting metadata | Image beside a dismissible inspector | The same observation, with the inspector open only where useful |

These are choices for Field Notes. A reader with one book open may need a single centred column at every width.

### Preserve the task through a change of shape

A [NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview) can collapse into a stack. Bind selection to stable identifiers. Let the container choose the useful column first. If an unusual route opens the wrong column, consider the preferred compact column binding on supported systems. Observe changes from Back too. A binding that continually forces the detail column to the front can trap the person in the editor.

Keep the draft above any conditional layout branches. Bind the sheet to the object being edited, with a stable identity. A change from popover to sheet should neither reinitialise the draft nor perform a second save. If its source row disappears, revalidate the object before committing. Explain why the operation is unavailable and preserve recoverable input.

The current [iPhone Duo engineering guide](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo) illustrates why “phone equals compact” fails. A scene can move between displays, intersect a fold, or place system bars vertically along a side. Use container geometry and system placements. Give toolbar actions both a title and an icon so they can survive a change of presentation or move into overflow. Check the close and commit actions separately. A custom strip fixed to the lower edge misses these adaptations.

For two related views such as a live preview and its controls, SwiftUI’s [ArrangementView](https://developer.apple.com/documentation/swiftui/arrangementview) on iOS and iPadOS 27.1 or later can account for reserved regions. A split arrangement can separate the views along either axis. An overlay arrangement can put controls over content when flat, then separate them when folded. On earlier systems keep an adaptive stack or split layout. Use a navigation container when the relationship is hierarchical.

### Check the lifecycle before debugging pixels

Apple’s [UIKit migration guidance](https://developer.apple.com/documentation/UIKit/transitioning-to-the-uikit-scene-based-life-cycle) makes the scene lifecycle a launch requirement for UIKit apps built with the 27 SDKs and running on version 27 of iOS, iPadOS, Mac Catalyst, tvOS or visionOS. This is distinct from allowing several simultaneous windows. Route connections, incoming activities and restoration to the appropriate scene. A SwiftUI app already using the scene lifecycle needs no extra app delegate purely for this purpose.

[Technical Note 3192](https://developer.apple.com/documentation/technotes/tn3192-migrating-your-app-from-the-deprecated-uirequiresfullscreen-key) explains why a legacy full-screen setting cannot guarantee fixed dimensions. With the iOS 27 SDK and corresponding operating systems, the old opt-out can result in a discrete resize at the end of a drag. Test both continuous and final-size changes. Recompute image fitting from the actual viewport, preserve the marked point in image coordinates, and let the window move between displays.

### Exercise more than touch

On iPad, expose commands through the [menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) as well as touch controls. Keep their availability consistent with the active selection. A person might draw with [Apple Pencil](https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble), pan with a finger, enter a caption using Scribble and invoke Undo with a keyboard. Document which gestures mark the image. Respect the configured Pencil shortcuts and provide an onscreen way to switch tools.

**Acceptance run.** Edit offline, bring up the software keyboard, narrow the window, attach a keyboard and reopen the sidebar. Where supported, repeat across display and fold changes. Verify that the selected point stays on the same image feature, Cancel and Save are reachable, and saving creates one edit. Then open a second window. Its selection must change independently even when both windows read the same store.
