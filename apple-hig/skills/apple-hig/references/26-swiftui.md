# 26 SwiftUI from model to observable behaviour

**In this chapter**

- Put state where its lifetime belongs
- A small, inspectable recovery screen
- What a production version still needs

### Put state where its lifetime belongs

The hard part of SwiftUI design is often deciding what must outlive a particular view. [SwiftUI model data](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app) flows most clearly when each fact has one owner. A row can disappear at any moment during scrolling. An upload that matters to the whole notebook needs a longer-lived owner.

| Fact | Suitable owner | What to avoid |
|---|---|---|
| Whether a label is expanded | View-local [State](https://developer.apple.com/documentation/swiftui/state) when losing it is harmless | Writing a global preference on each tap |
| Selected record, open inspector and query | Scene or navigation owner | Sharing one selection across all windows |
| Restorable route identifier | Small, appropriate [SceneStorage](https://developer.apple.com/documentation/swiftui/scenestorage) value or platform restoration activity | Treating restoration data as durable document storage |
| Draft and its base revision | Editor session, backed by recoverable storage where promised | Reconstructing it every time the source record changes |
| Uploads and receipts | Transfer service or persistent store | Starting another upload whenever a row appears |
| Which control is editing | [FocusState](https://developer.apple.com/documentation/swiftui/focusstate) or native responder | Equating keyboard focus with selection or spoken focus |

Observation-based models can reduce unnecessary redraws when a view reads only the fields it needs. Use the project’s existing observation system if it works. A binding grants the ability to write. A view that only displays a name can take a plain value. A button that must validate, persist and report a change benefits from a named action. An unconditional binding to the persisted record would bypass Cancel in a transactional editor.

When starting asynchronous work, decide who may cancel it. Suggestions for the current query can follow the view’s lifetime. A transfer promised after dismissal belongs elsewhere. Cancel obsolete work where possible and independently check identity on delivery. Cancellation is cooperative. Work may complete after a new view or account has replaced the original.

### A small, inspectable recovery screen

The following **illustrative iOS 17+ fixture** uses SwiftUI and [Observation](https://developer.apple.com/documentation/observation). Its two rows have distinct stable identities. A preview supplies a successful fake operation. The production operation would wait for a verified receipt for the intended attachment revision. This example exercises foreground UI behaviour only. It contains no networking, disk persistence or authority to claim real delivery.

The illustrative UI test in §29 relies on the same identifiers. For clarity this fixture uses two immutable attachment identities, no deletion and one operation per item at a time. The actor-isolated model checks the failed state again when the action executes, before reaching an await.

```swift
import Foundation
import SwiftUI
import Observation

@MainActor @Observable
final class RecoveryModel {
    enum Phase: Equatable { case failed, paused, sending, uploaded }
    enum Photo: String, CaseIterable, Identifiable {
        case a = "A", b = "B"
        var id: String { rawValue }
    }

    private(set) var first = Phase.failed
    private(set) var second = Phase.paused

    func phase(of photo: Photo) -> Phase {
        switch photo {
        case .a: return first
        case .b: return second
        }
    }

    private func set(_ phase: Phase, for photo: Photo) {
        switch photo {
        case .a: first = phase
        case .b: second = phase
        }
    }

    func retry(_ photo: Photo,
               send: @MainActor (Photo) async throws -> Void) async {
        guard phase(of: photo) == .failed else { return }
        set(.sending, for: photo)
        do {
            try await send(photo)
            set(.uploaded, for: photo)
        } catch {
            set(.failed, for: photo)
        }
    }
}

@MainActor
struct RecoveryScreen: View {
    @State private var model = RecoveryModel()
    let send: @MainActor (RecoveryModel.Photo) async throws -> Void

    var body: some View {
        NavigationStack {
            List {
                ForEach(RecoveryModel.Photo.allCases) { photo in
                    Section {
                        status(photo)
                    } header: {
                        Text("Photo \(photo.id)")
                    }
                }
            }
            .navigationTitle("Heron at East Pool")
        }
    }

    @ViewBuilder
    private func status(_ photo: RecoveryModel.Photo) -> some View {
        let key = "photo.\(photo.id)"
        switch model.phase(of: photo) {
        case .failed:
            Text("Photo saved here. Upload failed.")
            Button("Retry Upload") {
                Task { await model.retry(photo, send: send) }
            }
            .accessibilityLabel("Retry Upload for Photo \(photo.id)")
            .accessibilityIdentifier("\(key).retry")
        case .paused:
            Text("Paused")
                .accessibilityIdentifier("\(key).paused")
        case .sending:
            ProgressView("Uploading Photo \(photo.id)")
        case .uploaded:
            Text("Uploaded")
                .accessibilityIdentifier("\(key).uploaded")
        }
    }
}

#Preview {
    RecoveryScreen { _ in }
}
```

**How to exercise the example.** In a disposable iOS test app with the snippet included, use `RecoveryScreen { _ in }` as the root of a `WindowGroup` for the success case. For the failure case use `RecoveryScreen { _ in throw URLError(.notConnectedToInternet) }` with Foundation imported. To hold the sending state, use a controllable test double that suspends until the test releases it. Test doubles belong in the test build. A production launch variable must not grant access to a fake account or bypass authentication.

A disposable **test app** can connect the fixture to §29 with this entry point in a separate file. Replace the generated entry point in the test host, keeping the shipping app untouched. The ordinary launch simulates a second failure. The UI test selects the successful fake. Both paths start with A failed and B paused.

```swift
import Foundation
import SwiftUI

@main
struct FieldNotesFixtureApp: App {
    var body: some Scene {
        WindowGroup {
            RecoveryScreen { _ in
                let environment = ProcessInfo.processInfo.environment
                guard environment["FIELD_NOTES_SCENARIO"] == "failed-A-paused-B"
                else { throw URLError(.notConnectedToInternet) }
            }
        }
    }
}
```

The preview’s immediate completion can skip a visible progress frame. That is reasonable for this scenario. In the delayed case, there should be one progress indicator for A and no change to B. During a second failure the button returns. Inspect where VoiceOver goes when the button disappears and whether a message that repeats the original failure adequately communicates the new outcome. A real app can report a cause-specific retry message and a way to resume B.

### What a production version still needs

The fixture assumes that a thrown error means a known failure. A timeout after a remote commit violates that assumption. Introduce a checking state and reconcile against the service as in §07. Handle cancellation independently of failure. Persist the local attachment and operation identity before claiming either will survive termination. Scope state by account, observation, attachment and revision. Recheck authorisation on resumption. A production list uses model records and stable IDs instead of two fixed slots.

One useful review is to change the data while the action is in flight. Replace photo A with an edited revision in a second window. The original receipt may complete the original operation. It cannot turn the new version’s status into Uploaded. The old view’s disappearance must not be mistaken for success. Test whether a view-specific [State](https://developer.apple.com/documentation/swiftui/state) owner can actually uphold the promised lifetime and move the operation when it cannot.
