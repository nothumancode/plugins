# 21 CarPlay and the car

Does the task belong in the car at all? Coordinates in a notebook do not make it a navigation app. Reviewing photographs and editing text can wait. A genuine navigation app guiding someone to an accessible trailhead has a different purpose and a defined route to integration.

### Establish eligibility and presentation

Check the current [CarPlay categories and developer guide](https://developer.apple.com/carplay/) and the [entitlement process](https://developer.apple.com/documentation/carplay/preparing-your-ios-app-for-carplay-development) for the proposed experience. Verify which templates the category and deployment target allow. Use those templates and their supported content regions. The host manages presentation across vehicle displays and input hardware. For example, send a list of named destinations and let the host determine how a driver moves through them.

Widgets and Live Activities have their own routes into CarPlay. A [widget marked as disfavoured for CarPlay](https://developer.apple.com/videos/play/wwdc2025/216/) can still be chosen, with interaction disabled. Treat the visible content as potentially shared. Removing interactivity alone offers no privacy protection. A widget that cannot be safely read at a glance needs different content or a more restrictive publication strategy.

### Minimise attention at every step

Apple’s [CarPlay HIG](https://developer.apple.com/design/human-interface-guidelines/carplay) assumes that the phone can be locked and out of reach. Complete setup before driving. A sign-in failure during a journey should leave any independently usable functions available and explain what can be resolved when parked. Avoid requesting a code, directing someone to unlock the phone or presenting a chain of decisions.

For a destination list, prioritise useful choices, distinguish similarly named places and respect [CPListTemplate.maximumItemCount](https://developer.apple.com/documentation/carplay/cplisttemplate/maximumitemcount). The vehicle can impose a limit across all sections. If favourites use the entire allowance, a final section of recent destinations may disappear. Choose a deliberate allocation before supplying items. Test with a limit smaller than the favourite count and with no network.

For audio, let the user initiate playback and activate the audio session when needed. Keep artwork and metadata off the critical path. Distinguish a temporary interruption from another audio source taking over. If the person paused during the interruption, resuming automatically would undo their choice. Leave overall volume under their control.

### Respect changes in vehicle capability

[CarPlay video](https://developer.apple.com/videos/play/wwdc2026/212/) is a separate, entitled experience for supported vehicles while parked. Use the host’s current playback capability. It can change during a session. The [Apple sample](https://developer.apple.com/documentation/carplay/integrating-your-video-app-with-carplay) demonstrates audio-only continuation when video becomes unavailable and lists iOS and Xcode 27.3 as its own prerequisites. Verify the actual SDK, vehicle and entitlement for the intended release. A parked demo gives no assurance about the transition away from parked video.

**Acceptance run.** Start with a locked phone. In CarPlay Simulator, exercise constrained lists, loss of connectivity, a call, a route change, disconnection and reconnection. Where applicable, change video availability during playback. Check touch and rotary navigation, day and night appearances, and the absence of a mandatory phone step. Validate readability and input on a stationary vehicle. Use simulation for moving-vehicle scenarios.
