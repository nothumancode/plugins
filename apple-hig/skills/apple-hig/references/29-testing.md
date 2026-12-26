# 29 Verification on Apple platforms

**In this chapter**

- Separate the claims before choosing tools
- Use previews to find the boundary
- Exercise an observable transition with XCUIAutomation
- Choose a small matrix with meaningful combinations
- Complete the manual pass
- Profile what someone actually experiences

“Retry works” can mean that a button responds, that the server receives exactly one photo, or that someone using VoiceOver can recover an upload without losing their caption. Each claim needs a different observation. Start with the most damaging plausible failure. In Field Notes, a reassuring “Synced” beside the wrong photograph could lead someone to discard the only surviving copy.

### Separate the claims before choosing tools

| Claim about the heron observation | Test that can support it | What remains open |
|---|---|---|
| An old acknowledgement cannot mark a newer edit as synced | Queue revisions 7 and 8. Deliver only receipt 7 and check 8 stays pending. In a second run, deliver 8 then 7 and check 8 stays synced. | Whether the pending state is visible and understandable |
| Retrying a timed-out send creates one remote attachment | In an isolated integration environment, accept the first request, lose its response, retry and inspect the stored records and bytes. | Whether the interface makes recovery possible |
| The retry action changes the right item onscreen | Run the UI test against a deterministic failed attachment with a second, untouched item as a control. | Whether an actual server accepted anything |
| Someone can recover without seeing the screen | Start from the notebook and complete the task using VoiceOver. Report the focus sequence and any missing information. | Other assistive technologies, languages and devices |

Use matching identities across these tests. The fixture should identify the notebook, observation, attachment and revision. A random response delay is a poor way to reproduce a race. A controllable service can hold a receipt until the test has introduced the next edit, then deliver it on demand. Put precise ordering tests near the model. Reserve the slower UI route for the consequences a person can observe.

### Use previews to find the boundary

In the [Xcode canvas](https://developer.apple.com/documentation/xcode/interacting-with-previews-in-the-canvas), compare a loaded screen, empty collection, failure with retained data and a long-running operation. Use the actual navigation and presentation containers for at least one preview. An isolated row cannot reveal a toolbar collision or a footer covering the last item. Live mode helps check interaction and asynchronous transitions.

For the `ObservationHeading` in §10, preview an unbroken long name, then a title with natural wrapping. Hold the date constant. Change the proposed width until the first layout gives way to the second. Examine both sides of that transition and repeat with a larger text setting. Check the sequence of elements as well as the final frame. If the change occurs during editing, confirm that the caret and draft survive in a running app.

A useful visual comparison fixes the content, appearance, locale, clock, window bounds and OS version. Compare the same fixture before and after the edit. Investigate unexplained differences before accepting new reference images. Anti-aliasing can change between runtimes. A missing status, truncated action or change in reading order deserves investigation even if it affects very few pixels.

### Exercise an observable transition with XCUIAutomation

[Apple’s testing documentation](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project) covers UI tests using Swift Testing and existing XCTest suites. Check the installed Xcode version on developer machines and CI before adopting a newer runner feature. Apple lists Swift Testing support for UI automation in the [Xcode 27.3 notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes). The illustrative iOS UI tests below use XCTest with Xcode 16.3 or later and the XCUIAutomation module.

The disposable host in §26 recognises a custom launch variable. It opens a fresh, isolated observation with two visible attachments. Photo A has failed, photo B remains paused and the fake service succeeds when A is retried. These identifiers belong to actual controls and visible status text. The state names in the identifiers are implementation choices. Spoken labels remain localised.

```swift
import XCTest
import XCUIAutomation

final class UploadRecoveryTests: XCTestCase {
    @MainActor
    private func openFailure() -> XCUIApplication {
        let app = XCUIApplication()
        app.launchEnvironment["FIELD_NOTES_SCENARIO"] = "failed-A-paused-B"
        app.launch()
        return app
    }

    @MainActor
    func testRetryUpdatesOnlyPhotoA() {
        let app = openFailure()
        let retry = app.buttons["photo.A.retry"]
        let uploaded = app.staticTexts["photo.A.uploaded"]
        let paused = app.staticTexts["photo.B.paused"]

        guard retry.waitForExistence(timeout: 5),
              retry.wait(for: \.isHittable, toEqual: true, timeout: 5),
              retry.isEnabled else {
            XCTFail("Photo A has no usable Retry action")
            return
        }
        XCTAssertFalse(uploaded.exists)
        XCTAssertTrue(paused.exists)
        retry.tap()

        XCTAssertTrue(uploaded.waitForExistence(timeout: 5))
        XCTAssertTrue(retry.waitForNonExistence(timeout: 5))
        XCTAssertTrue(paused.exists)
    }

    @MainActor
    func testFailedAttachmentAccessibility() throws {
        guard #available(iOS 17.0, *) else {
            throw XCTSkip("The iOS accessibility audit requires iOS 17")
        }
        let app = openFailure()
        guard app.buttons["photo.A.retry"].waitForExistence(timeout: 5) else {
            XCTFail("The failed attachment did not load")
            return
        }
        try app.performAccessibilityAudit()
    }
}
```

The explicit audit guard applies to an iOS target. Check [the method’s availability](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit%28for%3A_%3A%29) for other targets. The §26 fixture itself requires iOS 17. Keeping the behavioural test independent also lets projects with an older-compatible model exercise that path on earlier runtimes. A version guard cannot make an unknown declaration compile against an older SDK.

[Existence](https://developer.apple.com/documentation/xcuiautomation/xcuielement/exists) means membership in the UI hierarchy. A [hit test](https://developer.apple.com/documentation/xcuiautomation/xcuielement/ishittable) asks whether the automation framework can interact with the element at a visible point. A hidden or offscreen button can satisfy the former. The sample expects Retry to be visible without scrolling in this specific fixture. In a deliberately scrollable state, exercise the scroll first. The five-second waits bound a test environment. They make no promise about acceptable production latency.

This test observes B before and after the action. Only a separate service assertion can establish that B received no requests. Add a language-specific check when the wording of a status is itself the risk. A stable identifier can persist even while a translation says the opposite of what happened.

### Choose a small matrix with meaningful combinations

Use [test plans](https://developer.apple.com/documentation/xcode/organizing-tests-to-improve-feedback) to group targets, scenarios and configurations. Specify application language and region independently. Run destinations select the hardware or simulator and OS. Some scenarios require manual settings, real hardware or a controlled service. Identify the owner of each condition.

| When | Combination | Observation |
|---|---|---|
| Every relevant change | A small supported phone, default language, fresh data, then a retained draft | Save, close, reopen and edit the intended item |
| Layout or copy change | Narrow window, longest localisation, accessibility text size, keyboard present | Reach the last field, correction and primary action |
| Navigation change | Right-to-left language, resizable iPad window, keyboard, selected detail | Collapse, navigate back once, expand and verify selection |
| Visual change | Bright and dark photos, both appearances, increased contrast, reduced transparency | Read the title and distinguish the focused control across the scroll range |
| Storage or sync change | Oldest supported OS and current OS, upgrade data, offline relaunch, delayed receipt | Preserve local bytes, revision and notebook identity |
| Release candidate | Representative hardware, natural input, real permissions and assistive settings | Complete the task and recover from one deliberate interruption |

On a Mac, discover the actual shared scheme, test plan and destination. This example assumes a workspace called `FieldNotes`, a plan called `Recovery` and an available simulator identifier in `SIMULATOR_UDID`. Use the corresponding project argument for a project-only build. Run from a directory containing the workspace.

```bash
set -eu
xcodebuild -workspace FieldNotes.xcworkspace -scheme FieldNotes -showTestPlans
xcodebuild -workspace FieldNotes.xcworkspace -scheme FieldNotes -showdestinations

run_dir=$(mktemp -d "$PWD/TestRun.XXXXXX")
results="$run_dir/Recovery.xcresult"
printf 'Result bundle  %s\n' "$results"
xcodebuild -workspace FieldNotes.xcworkspace -scheme FieldNotes \
  -destination "platform=iOS Simulator,id=${SIMULATOR_UDID:?Select a simulator}" \
  -testPlan Recovery -resultBundlePath "$results" test
xcrun xcresulttool get test-results summary --path "$results"
```

Preserve the result bundle on failure as well as success. The shell example exits at a failed test, so CI should collect the bundle in an unconditional reporting step. Inspect [the test report](https://developer.apple.com/documentation/xcode/running-tests-and-interpreting-results) or [xcresulttool output](https://developer.apple.com/documentation/xcode-release-notes/xcode-16_3-release-notes) for the expected test names, configurations, skips and failures. A plan that excludes the new target can produce a deceptively green build.

### Complete the manual pass

An [accessibility audit](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app) samples a screen. Run it again after revealing an error, presenting a sheet or scrolling to a different set of controls. Investigate individual findings in Accessibility Inspector. Where a tool misclassifies an element, retain the specific finding and reasoning for any narrowly scoped exception.

For the [manual tests](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app) in §09–11, give the tester the goal and withhold the route. Try “Find which photo is still on this device only, upload it and continue editing the observation.” With VoiceOver, listen for a distinguishable name, an actionable error and a sensible next focus location. With Voice Control, use visible names. With Switch Control, check whether scanning reaches Retry before the interface changes. With Full Keyboard Access, enter and leave the editor and dismiss any secondary presentation. Log where help was necessary. A tester who knows the hidden gesture can miss a discoverability failure.

### Profile what someone actually experiences

Choose a repeatable route such as scrolling 200 photo rows while one upload advances. Use a [release-like performance configuration](https://developer.apple.com/documentation/xcode/writing-and-running-performance-tests) on [representative hardware](https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices). Compare equivalent devices, builds, thermal conditions and data. Measure cold image decoding separately from a warm cache.

A stalled response to a tap suggests investigating a [hang](https://developer.apple.com/documentation/xcode/understanding-hangs-in-your-app). A disrupted animation points towards a [hitch](https://developer.apple.com/documentation/xcode/understanding-hitches-in-your-app). A responsive list waiting for a server is a third problem. Mark the action, first feedback and eventual result separately so a long request cannot conceal a delayed first frame.

In [SwiftUI Instruments](https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance), select the troublesome interval. For one long view update, inspect its call tree in Time Profiler. For many short updates, inspect the cause-and-effect graph. A single progress value read by the entire notebook can repeatedly invalidate every visible row. Narrow that dependency to the affected attachment and repeat the same route. Verify both the timing and the correctness of progress after scrolling away and back.

**Report the boundary of the evidence.** Record the revision, build configuration, runtime, device, fixture, operation, expected outcome, observed outcome and relevant artefact. Keep private user data out of [screenshots](https://developer.apple.com/documentation/xcuiautomation/xcuiscreenshot) and logs. Distinguish executed checks, skipped checks and outstanding hardware tests. When only source inspection is available, name the inspected behaviour and give a reproducible test. A proposed check becomes evidence only after someone runs it.
