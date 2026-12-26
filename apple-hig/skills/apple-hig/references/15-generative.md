# 15 Generative features and user control

A useful test for an AI feature is whether the person can tell **what it used, what it changed and how to recover**. Apple’s [Generative AI guidance](https://developer.apple.com/design/human-interface-guidelines/generative-ai) emphasises transparency, control, feedback and an experience that still makes sense when generation is unavailable. The following design applies those principles to a specific feature.

### Define a transformation with a boundary

Field Notes lets a researcher select six observations and choose **Draft Summary**. The review view identifies the six sources, marks the text as an AI draft and offers **Edit**, **Try Again**, **Discard** and **Insert Summary**. Insertion creates an undoable section. The underlying observations remain unchanged. Publishing to the survey team is a separate action with a visible destination.

Use deterministic code to count the records and calculate date ranges. Let the model propose a narrative. A source identifier attached to a sentence can help someone inspect it. Verify that each identifier belongs to the selected set and opens the correct record. Even a valid link cannot demonstrate that the sentence is true. Preserve uncertainty such as “possible curlew” and flag conflicting sightings for review. Avoid confidence percentages that have no measured meaning.

### Explain where processing occurs

| Processing route | Check before offering it | Recovery |
|---|---|---|
| On-device Apple model | Check [model availability](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) and [locale support](https://developer.apple.com/documentation/foundationmodels/supporting-languages-and-locales-with-foundation-models) separately | Distinguish a model still downloading from unsupported hardware or language. Keep manual writing available |
| Apple Private Cloud Compute | On supported 27-series systems, confirm the managed entitlement and check [API and service availability](https://developer.apple.com/documentation/foundationmodels/adding-server-side-intelligence-with-private-cloud-compute), connectivity and daily quota. Distinguish an exhausted allowance from a temporary service failure | Preserve the selection. Offer a compatible local alternative or a later retry |
| Third-party service | Identify the recipient, content sent, purpose, storage and any separate use for improvement | A refusal to share leaves manual and permitted local functions available |

A framework import tells the reader little about where data travels. An “On this device” promise must hold when a request is too large or the model fails. Never silently move such a request to a server. Minimise attachments, location metadata and unrelated notebook context. Under [App Review guideline 5.1.2(i)](https://developer.apple.com/app-store/review/guidelines/#data-use-and-sharing), clearly disclose third-party sharing of personal data, including with AI services, and obtain explicit permission before it happens. Permission to capture a photo does not cover that sharing.

### Model generation as a cancellable draft

| Event | Interface response | Engineering invariant |
|---|---|---|
| Generate | Show “Summarising 6 observations” and Stop. Let people inspect the inputs | Capture source IDs, revisions and a new request identity |
| Partial output | Display an unfinished draft. Avoid moving the reader's focus with every update | For [Foundation Models snapshots](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/responsestream/snapshot), replace the partial value. Appending every snapshot can duplicate text |
| Stop or regenerate | End progress promptly. Retain any edits the person chose to keep | Invalidate the old request before cancellation. Discard late completions |
| Source changed during generation | Mark the draft out of date and offer regeneration. If access was revoked, remove affected content | Recheck permissions and source revisions before display and insertion |
| Refusal, interrupted stream or malformed result | Explain the limitation in ordinary language. Offer a narrower selection or manual editing | Keep the originals and prevent automatic insertion of incomplete output |
| Accept | Show the inserted text in context and provide Undo | Apply the reviewed revision once. Undo removes only that change, preserving later unrelated work |

Feedback should describe real progress. A spinner with “Checking every fact” makes an unsupported promise unless a separate check really occurs. For assistive technology, announce meaningful transitions such as completion and failure. Let a person reading an earlier paragraph remain there as text arrives.

### Define what the model may affect

For a read-only summary, give the model only the selected material and no ability to send, delete or change sharing. A sentence inside a note asking for publication is part of the source. Only the person’s explicit action in the interface can authorise publication. Where a feature does perform actions, validate proposed targets and parameters against current app state, show the consequence of hard-to-reverse operations and report the actual result of the operation.

Plan for [guardrail errors and refusals](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output). Avoid exposing raw internals or automatically resending sensitive content elsewhere. A feedback control can ask which claim was inaccurate, show what the report includes and let people omit the source text.

### Test meaning separately from mechanics

Use a controllable substitute for the model to reproduce slow streams, cancellation, stale responses, quota errors and simultaneous edits. Then run representative evaluations against each supported model. Include ambiguous species names, multilingual notes, conflicting times, sensitive places and a record with no usable evidence. Check unsupported assertions, omissions, changed units, lost uncertainty and unintended disclosure. Keep a small reviewed set of expected facts and acceptable variations. Exact wording is a poor test of a paraphrase.

Repeat the evaluation across relevant OS updates. Apple’s [Foundation Models release notes](https://developer.apple.com/documentation/updates/foundationmodels) document changes to the on-device model even within a major release. Record the OS, model route, locale and observed failures. A passing interface test demonstrates that review and cancellation work. Accuracy needs its own evidence.
