# 12 First use, privacy and accounts

A person standing in the rain with one free hand wants to record an observation. Every screen between launch and the first saved sentence spends some of the time they have to see it. That is the design constraint for Field Notes. A banking app opening a private balance has a different constraint. Identify the first **useful and permissible** action before designing the welcome screen.

### Launch into the intended task

Apple’s [launch guidance](https://developer.apple.com/design/human-interface-guidelines/launching) distinguishes the static launch surface from the working interface. On iOS and iPadOS, match the initial background and stable geometry in both appearances. Omit text that cannot be localised there, fabricated rows and logos that disappear when the app starts. Time the transition on a cold launch with an empty cache and no network. A blank screen after a perfectly matched launch screen is still a delay.

**Distribution check.** [TN3208](https://developer.apple.com/documentation/technotes/tn3208-preparing-your-apps-launch-screen-to-meet-app-store-requirements) covers iPhone and iPad uploads built with the iOS 27 SDK or later, including distribution through alternative app marketplaces. App Store Connect validates the built `Info.plist` for a launch configuration. Verify one of `UILaunchScreen`, `UILaunchScreens`, `UILaunchStoryboardName` or `UILaunchStoryboards` in the archive.

A practical routing policy for Field Notes is to resolve an explicit destination first, then a restorable scene, then the default notebook. A request to view a shared observation may need authentication. Preserve its destination through sign-in, check access again and open the observation when permitted. Keep any unrelated draft intact. A revoked invitation ends in an explanation with a route to the person’s own notebooks. An offline check ends in a retry state. Treating both as “Observation deleted” destroys trust.

On an ordinary relaunch, restore the selected notebook, observation and meaningful reading position using stable identifiers. Gate private content before drawing it. For UIKit scenes, remove sensitive information before the system takes its [background snapshot](https://developer.apple.com/documentation/uikit/preparing-your-ui-to-run-in-the-background). Inspect the app switcher and the first frame on return. A briefly visible title can disclose as much as a fully loaded view.

### Teach the first unfamiliar step

On first use, show an empty notebook with **New Observation**. Saving the first entry teaches creation, persistence and the location of the list. Once there are several observations, a contextual tip can introduce filtering. Eligibility should end when the person filters successfully or dismisses the tip. Use [TipKit](https://developer.apple.com/documentation/tipkit) where available and test eligibility with a fresh store and a returning profile.

A feature that requires a tip to be usable needs a clearer label or affordance. Keep optional tours skippable and available later in Help. If a required setup step fails, retain progress and explain the dependency. Apple’s [onboarding guidance](https://developer.apple.com/design/human-interface-guidelines/onboarding) also favours delaying large downloads, purchases and review requests. A [StoreKit review request](https://developer.apple.com/documentation/storekit/requesting-app-store-reviews) can be suppressed by the system. No subsequent action should depend on a prompt appearing.

### Let the action determine the permission

| Person's action | Appropriate mechanism | What to preserve on failure |
|---|---|---|
| Attach an existing image | [PhotosPicker](https://developer.apple.com/documentation/photosui/photospicker) or [PHPickerViewController](https://developer.apple.com/documentation/photokit/selecting-photos-and-videos-in-ios) for user-selected media, without requesting general library access | Draft, existing attachments and the option to select another image |
| Take a new still photo | [Camera authorisation](https://developer.apple.com/documentation/avfoundation/requesting-authorization-to-capture-and-save-media) when starting capture. A silent still photo has no need for microphone access | Return to the editor with an option to choose a photo |
| Mark the current location once | A supported [LocationButton](https://developer.apple.com/documentation/corelocationui/locationbutton) can grant temporary access. Explain if a rough location suffices | Offer manual place entry or omit the location |
| Manage a collection in the photo library | Request the appropriate [PhotoKit access level](https://developer.apple.com/documentation/photokit/delivering-an-enhanced-privacy-experience-in-your-photos-app). Treat a limited selection as usable | Show permitted items and a way to update the selection where supported |

The [privacy HIG](https://developer.apple.com/design/human-interface-guidelines/privacy) calls for a specific purpose string. “Take photos to attach to your field observations” describes an outcome. “Camera access is required” repeats the alert. Localise the description and check it on a device with permissions reset.

Most features can go directly from an intentional action to the system request. If an explanatory pre-alert is necessary, Apple specifies one neutrally labelled action such as **Continue** that opens the system alert. The narrow exception for additional actions concerns required legal consent. Avoid copying the alert, pointing at Allow or rewarding consent. This guidance applies to a dedicated pre-alert. People can still choose **Enter Place Manually** in the ordinary editor before starting a location request.

Model only the statuses the particular API exposes. Ask while undetermined. When denied, explain what remains possible and offer a Settings route if it can help. For a restricted capability, avoid promising a Settings switch can fix it. After returning, re-read authorisation. A person may have changed the scope, left it unchanged or revoked access while another scene remained open.

**A picker result is a reference.** Loading its representation can fail, especially with an iCloud asset offline. Insert a pending attachment with its own identity and show progress in that slot. If the person removes it or switches drafts, a late transfer must not recreate it or attach the image to the new draft. Test with two transfers completing in reverse order.

### Make entering and leaving an account equally clear

If capture works locally, defer sign-in to **Sync Across Devices** or **Join Notebook**. Say what will upload and how existing local notes will be handled before merging. Cancellation returns to the previous local state. Where an account is fundamental, say why on the sign-in view. Prefer system authentication, support passkeys where appropriate and label only methods available on the device. Follow [Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts) and [Sign in with Apple](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple), including respecting a private relay email address. For third-party primary login services, check [App Review guideline 4.8](https://developer.apple.com/app-store/review/guidelines/#login-services) for equivalent login options and exceptions.

**Store requirement.** Apps distributed through the App Store that support account creation must let people initiate [account deletion](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/) within the app, including automatically created guest accounts. If completion requires a website, link directly to the deletion page. Explain retained records, timing and separate subscription consequences. Warn that an auto-renewable subscription can continue billing through Apple, and give people a route to manage it. If offering deletion at subscription expiry, retain an immediate option. With Sign in with Apple, revoke the user’s tokens as part of deletion. Report completion accurately. Sign Out, Remove Downloads and Delete Account have different effects and deserve separate labels.

**Test the boundary.** Sign out of account A while offline, then sign into B. Inspect the restored route, recent items, search index, thumbnails, widgets and pending transfers. No action for A should execute as B. A failed sign-out or deletion request must say what remains active and what happened to unsent work.
