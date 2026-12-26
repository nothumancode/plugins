# 25 Audio, video and games

A person playing a bird call wants it to be audible. Someone adding a note while listening to a podcast probably wants their podcast to continue. The difference is the role of sound in the current task. Treat that role as part of the interface.

### Decide what owns playback

For iPhone and iPad, match [audio behaviour](https://developer.apple.com/design/human-interface-guidelines/playing-audio) to the activity. Configure [`AVAudioSession`](https://developer.apple.com/documentation/avfaudio/avaudiosession) at the point of use. Release temporary ownership when finished so other audio can recover.

| Activity | Plausible category | Observable expectation |
|---|---|---|
| Incidental game feedback | `.ambient` | Respects Silent mode and mixes with other audio. Visual feedback carries the same event |
| Deliberate listening | `.playback` | Audible in Silent mode at the person’s chosen volume. Background playback requires appropriate configuration |
| Recording only | `.record` | The app shows active capture and preserves the recording through a recoverable interruption |
| Recording while monitoring | `.playAndRecord` | The selected input and output routes are clear. Monitor levels avoid unexpected feedback |

Do not raise the device volume to make a quiet recording audible. For an app with a continuing playback experience, keep [Now Playing metadata](https://developer.apple.com/documentation/mediaplayer/mpnowplayinginfocenter), elapsed time and supported [remote commands](https://developer.apple.com/documentation/mediaplayer/mpremotecommandcenter) consistent with the actual player. A two-second success sound has no reason to take over the Lock Screen.

**Interruption test.** Start playback through headphones, receive a call, press Pause remotely during the interruption and end the call. The last explicit choice was Pause. A system recommendation to resume does not override it. On a separate run, unplug headphones during playback and verify the audio stays paused until the person chooses to resume. See [audio route changes](https://developer.apple.com/documentation/avfaudio/responding-to-audio-route-changes).

Apple’s [audio interruption guidance](https://developer.apple.com/documentation/avfaudio/handling-audio-interruptions) describes session activation, deactivation and resumption recommendation notifications on iOS, tvOS, visionOS and watchOS 27 or later. Use the applicable lifecycle APIs on those targets and handle legacy interruption notifications on earlier systems. Observe the player’s actual state. Waiting for media, pausing deliberately and losing an audio session may all stop the playhead, but each needs a different response.

### Capture and edit without risking the source

[App Review guideline 2.5.14](https://developer.apple.com/app-store/review/guidelines/#software-requirements) requires explicit consent and a clear visual or audible indication when recording user activity. For a voice observation, place **Record** next to the intended notebook. Show an elapsed time, a text state and **Stop** only when capture actually starts. Make active, paused and interrupted states distinguishable without colour. Avoid announcing every elapsed second.

Treat [recorder completion and encoding errors](https://developer.apple.com/documentation/avfaudio/avaudiorecorder) as events distinct from tapping Stop. Preserve playable segments after a call. Describe a gap in the recording and offer to continue. A disconnected microphone, denied permission or full disk should not produce a plausible-looking silent attachment marked complete.

For a trim operation, preserve the original and keep the selected range separately. Offer an audition of the selection, precise start and end adjustment without dragging, and a clear distinction between **Save as New Clip** and **Replace Original**. During [export](https://developer.apple.com/documentation/avfoundation/avassetexportsession), keep the original until the new file is usable. Cancel immediately before completion and verify neither the source nor an unrelated clip is overwritten.

### Make video usable in every presentation

Start with the [system video player](https://developer.apple.com/design/human-interface-guidelines/playing-video), such as [AVPlayerViewController](https://developer.apple.com/documentation/avkit/avplayerviewcontroller) or [AVPlayerView on Mac](https://developer.apple.com/documentation/avkit/avplayerview). Preserve the original aspect ratio and let the player fit the available space. Keep captions, controls and the subject visible when moving from inline to full screen, Picture in Picture or an external route. Returning should reveal the same item at its current position with one active audio stream.

Supply accurate captions, speaker identification, meaningful sound cues and audio description where needed. Preserve [automatic media selection](https://developer.apple.com/documentation/avfoundation/avplayer/appliesmediaselectioncriteriaautomatically) driven by system preferences and let people [choose another track](https://developer.apple.com/documentation/avfoundation/selecting-subtitles-and-alternative-audio-tracks). Verify the actual delivered files. A captions button cannot repair a missing track. Check a portrait clip, a wide film, long translated captions and seeking on a slow connection. For live material, distinguish **Go Live** from resuming behind the live edge.

### Define what SharePlay shares

When reviewing a recording together, share the item, playback position and transport actions. Keep volume, captions, accessibility settings and unrelated notes private to each participant. Identify consequential changes so a remote pause does not look like a network failure. An invitation should state what is being shared before anyone joins.

Use the player’s [playback coordinator](https://developer.apple.com/documentation/avfoundation/avplayerplaybackcoordinator) for coordinated playback. Use [Group Activities messages](https://developer.apple.com/documentation/groupactivities/synchronizing-data-during-a-shareplay-activity) for additional shared state, such as a selected annotation. A late joiner needs a current snapshot before incremental edits. Verify an unauthorised participant sees the appropriate access step, a reconnect restores the group position, and leaving locally does not unexpectedly end the session for everyone. Apple’s [SharePlay guidance](https://developer.apple.com/design/human-interface-guidelines/shareplay) also covers differing levels of immersion and personal comfort on Vision Pro.

### Build game controls around decisions under pressure

In a wildlife identification game, the player pans across a reed bed, spots movement and marks a bird before it disappears. Dragging the scene and tapping the bird may eliminate two virtual sticks and a targeting button. If the thumb obscures small birds, offer an offset reticle or a separate **Mark** control. Test both while the scene is moving. A still screenshot misses the occlusion.

- **Reach.** Apple’s [game control guidance](https://developer.apple.com/design/human-interface-guidelines/game-controls) specifies at least 44 × 44 pt for frequently used virtual controls and 28 × 28 pt for less important ones. Enlarge targets where fast reactions demand it. Keep movement away from system gestures and critical information clear of both thumbs. [Touch Controller](https://developer.apple.com/documentation/touchcontroller) supports customisable controls in Metal games.
- **Input continuity.** Bind actions such as Mark and Pause to each supported input. Update hints using the active controller's [remapped symbol](https://developer.apple.com/documentation/gamecontroller/gccontrollerelement/sfsymbolsname), with a readable fallback. Let people remap keys. Disconnect a controller mid-action and clear held input. Pause a local round where appropriate or offer a route back into a continuing multiplayer game.
- **Perception.** Pair a bird call with a directional cue and a descriptive caption. Distinguish team or target colours with shapes. Provide adjustable text, reduced camera shake and alternatives to rapid tapping or sustained holds. Respect [Dim Flashing Lights](https://developer.apple.com/documentation/mediaaccessibility/responding-to-changes-in-the-flashing-lights-setting). Test real-time effects separately from decoded video.
- **Navigation.** Make tutorials replayable. Verify menus, pause, settings and results with each supported input. For a custom UIKit rendering surface, expose meaningful [accessibility elements](https://developer.apple.com/documentation/uikit/uiaccessibilityelement) for actions and status. Announce a changed objective once, leaving decorative particles out of the reading order.

For a final [gameplay review](https://developer.apple.com/design/human-interface-guidelines/designing-for-games), complete the first round with sound off, increased text size and reduced motion. Repeat with a different input device and a narrow aspect ratio. Record which essential clues disappeared, which actions became impossible and whether saved progress survives suspension. Fix the missing information or interaction before polishing the effects.
