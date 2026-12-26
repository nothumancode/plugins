# 31 Source notes and maintenance

### Which evidence answers which question

The article links throughout the chapters lead to primary sources. The following starting points cover a fresh implementation or a future audit. Guidance and API pages are live documents and can change after this edition.

| Question | Primary starting point | What to compare |
|---|---|---|
| What behaviour fits this platform? | [HIG overview](https://developer.apple.com/design/human-interface-guidelines/) and [platform starting points](https://developer.apple.com/design/human-interface-guidelines/getting-started) | Platform considerations, the component page and its change log |
| Has Apple revised that advice? | [What’s new in design](https://developer.apple.com/design/whats-new/) | Dates, platform scope, new articles and updated design resources |
| Which control or API implements it? | [SwiftUI](https://developer.apple.com/documentation/swiftui), [UIKit](https://developer.apple.com/documentation/uikit), [AppKit](https://developer.apple.com/documentation/appkit) | Declaration, availability, target, SDK, and supported fallbacks |
| What changed during migration? | [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) and [Xcode release notes](https://developer.apple.com/documentation/xcode-release-notes) | Link-time changes, runtime behaviour, platform exceptions and known issues |
| Which assets and templates apply? | [Apple Design Resources](https://developer.apple.com/design/resources/) and [SF Symbols](https://developer.apple.com/sf-symbols/) | Target platform, asset version, restrictions and appearance variants |
| How can a behaviour be tested? | [Accessibility testing](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app) and [Xcode test organisation](https://developer.apple.com/documentation/xcode/organizing-tests-to-improve-feedback) | How the task works with real inputs and realistic data |
| Can a product make a store claim? | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) and [accessibility label criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels/) | Exact current criteria, applicable distribution route and completed evaluation |

Many Apple documentation pages offer a Markdown representation through their “View Markdown” link. For example, [Design principles in Markdown](https://developer.apple.com/design/human-interface-guidelines/design-principles.md) exposes article headings and related topics. Where a page has several overloads, follow its exact declaration. A similar-looking path or a search-result summary can describe the wrong version.

### Why the guide is organised for coding agents

Three vendor guides informed the editorial design. They describe model behaviour and prompting. They have no authority over Apple interface conventions.

- **GPT-6.3 Astra.** OpenAI’s [GPT-6.3 guidance](https://developers.openai.com/api/docs/guides/latest-model) and [Codex prompting guide](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide) favour clear outcomes and ways to verify them while leaving room for judgement. Here a decision comes with an observable consequence and a counterexample. The implementation can fit the repository.
- **Claude Fable 5.2.** Anthropic’s [Fable 5.2 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) discusses how ownership, exceptions and overbroad rules affect coding work. The chapters separate product choices from platform constraints, distinguish a local fix from a migration and name what a sample leaves unresolved.
- **Claude Opus 5.6.** Anthropic’s [Opus 5.6 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) addresses visual quality, task scope and unnecessary instructions. The review examples make craft assessable through alignment, legibility, movement, focus and real content. A small relevant chapter can answer a narrow question without adding a long procedural script.

Those are editorial choices. No model comparison or performance improvement is claimed. The examples use English copy, dates and fictional records to make design decisions concrete. Localise product strings and verify actual platform behaviour before shipping. Swift and shell examples are illustrative. They were reviewed as text in an environment without Apple SDKs. No Apple-device test run or App Store certification is implied.

### Keep a project-specific reference small

When a new release arrives, compare the primary article and API notes with the project’s supported range. Re-run the interaction that justified the old workaround on both the oldest supported runtime and the new one. Preserve the old branch only while it has a demonstrated purpose. A record worth keeping names the original failure, affected versions, ownership of the fix and the condition for removing it.

A successful interface gives the person on the path a simple answer. The photograph is attached to the intended observation. The caption is still there. The app can say exactly which parts have reached the Mac, or which parts are still waiting. Everything from a system control to a retry policy contributes to that answer.
