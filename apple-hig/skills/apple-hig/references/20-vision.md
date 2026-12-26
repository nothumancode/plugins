# 20 Apple Vision Pro

A researcher comparing photographs should be able to put them side by side and read the annotations while sitting still. Reconstructing the site at scale might justify an immersive experience. Writing the caption rarely does. [Apple’s visionOS guidance](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos) recommends choosing the least immersion that serves each moment of the task.

### Choose a spatial container

| Task | Starting point | Engineering consequence |
|---|---|---|
| Read, compare, organise or edit | A window in the Shared Space | Keep text legible as the person repositions and resizes it. Support ordinary controls and keyboard input |
| Examine a bounded 3D specimen | A volume | Check the object at different angles and scales. Keep interactive parts reachable and contained |
| Place a reconstruction in the room | A mixed Full Space where appropriate | Preserve awareness of physical surroundings and provide a clear way back to the window |
| Explore a recorded environment | Progressive or full immersion by explicit choice | Explain the transition, provide an exit and restore the previous task on return |

A Full Space can retain passthrough even though other apps are hidden. This distinction matters to someone using a reference document in another app. A volume may let them do the entire comparison without losing the reference. Start with [system toolbars and tab bars](https://developer.apple.com/design/human-interface-guidelines/ornaments), which the system can present as ornaments. Keep custom ornaments close to their window and check that they do not collide when the window narrows.

### Make the intended object easy to acquire

In the default spatial interaction, a glance identifies a potential target and a gesture confirms the choice. The [system’s hover effect](https://developer.apple.com/design/human-interface-guidelines/eyes) provides feedback privately. The app does not receive a continuous record of where someone looks before tapping. Let the system display hover feedback. Avoid logic that treats a glance as consent, selection or an analytics event. A custom hover treatment that moves the target or reveals a competing target underneath it can make selection harder.

For a row of regular buttons, [Apple’s spatial layout example](https://developer.apple.com/design/human-interface-guidelines/spatial-layout) puts centres at least **60 pt apart**, with at least **16 pt** between the buttons. These figures describe spacing in a particular arrangement. They do not prescribe a 60 pt glyph. For a fixed-scale specimen, assess the angle a control occupies at the viewing distance. A tiny marker on a distant object may need a separate selectable label or a companion list.

A practical test is to put two nearly adjacent observations on a model. Each should have a stable highlight, a distinct accessible name and a route through a list of observations. Selecting one in the list should identify the same feature in the model. That route also helps a person who cannot reliably point at small details or who uses VoiceOver or Switch Control.

### Protect physical comfort

Keep related controls near one another and near the main viewing direction. For extended reading, [Apple suggests aiming for at least a metre of viewing distance](https://developer.apple.com/design/human-interface-guidelines/eyes) when positioning the content. Keep text on its supporting plane. Let the system recenter windows. Reserve direct manipulation for brief nearby interactions, and support indirect gestures with relaxed hands.

Rotate the specimen within a stable environment. Keep a stationary reference visible when the scene moves, minimise peripheral motion and provide a gentler transition such as a fade for large relocations. Follow the system’s [motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion). Avoid attaching a panel rigidly to someone’s head or requiring them to walk backwards to see a close button. Test seated use, left and right hands, and operation with minimal movement.

### Account for entry and exit

Opening an [immersive space](https://developer.apple.com/documentation/swiftui/immersive-spaces) is asynchronous. Preserve the selected reconstruction and the source window’s state. While the request is pending, prevent repeated activation. Handle the [result](https://developer.apple.com/documentation/swiftui/openimmersivespaceaction/result) explicitly. On `.opened`, reflect the active experience. On `.userCancelled`, return quietly to the existing task. On `.error`, retain a useful windowed view and offer recovery. Dismiss the current space before requesting a different one. Reconcile state when the system ends the experience independently.

**Acceptance run.** Enter, cancel entry, leave through the system, then re-enter. Repeat with reduced motion and different backgrounds. Check that controls remain legible against bright passthrough and dark scenes. Verify targeting, depth, comfort and exit on hardware in a safe stationary setting. A simulator can confirm that the right view opens. Physical comfort requires a wearer’s judgement.
