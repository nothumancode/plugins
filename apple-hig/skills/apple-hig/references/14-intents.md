# 14 App Intents, shortcuts and system search

### Give system actions the same meaning as app actions

A person might create an observation from Siri or Shortcuts without ever visiting the editor. Put the operation behind a shared application service. Each surface adapts its inputs, presents the outcome and handles missing context. This is an engineering choice that keeps the meaning of **Saved** consistent across processes.

| Building block | What it represents | Example and failure to catch |
|---|---|---|
| [AppIntent](https://developer.apple.com/documentation/appintents/creating-your-first-app-intent) | A named action with typed parameters and a result | Add Observation returns the new observation after persistence. Launching the editor alone cannot establish success |
| [AppEntity](https://developer.apple.com/documentation/appintents/defining-app-entities-for-your-custom-data-types) | Something people recognise and can select | A notebook has a stable identifier, a localised type name and display text. A rename leaves existing shortcuts intact |
| Entity query | Resolves identifiers and supplies eligible options | Return notebooks the current person can access. A removed notebook cannot silently resolve to the first remaining one |
| [App Shortcut](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts) | A useful preconfigured way to invoke an action | “Start a survey in Field Notes” works on first use or explains the missing prerequisite |
| [IndexedEntity](https://developer.apple.com/documentation/appintents/indexedentity) | A deliberate projection of content into Spotlight | A notebook the person chose to index can appear. A private location hidden from results must also be absent from searchable metadata |

### Match the system vocabulary before inventing a phrase

Apple’s June 2026 [schema guidance](https://developer.apple.com/documentation/appintents/making-actions-and-content-discoverable-by-apple-intelligence) favours a matching app schema for common actions on supported systems. For example, check the [Notes domain](https://developer.apple.com/documentation/appintents/app-schema-domain-notes) before defining a custom append-to-note operation. Match the semantics, including what the action changes. Starting a timed ecological survey is a distinctive operation well suited to a dedicated shortcut.

Apple’s [App Shortcuts HIG](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts) describes up to ten bundled shortcuts per app. Prioritise a few frequently repeated jobs. Choose short localised phrases that include the app name, with natural variants and at most one optional spoken variable. Resolve other required information as a follow-up. This limit on phrasing does not limit the underlying intent's parameters. On Mac, distinguish support for actions in user-built shortcuts from the bundled App Shortcuts experience, which the HIG currently excludes from macOS.

### Resolve ambiguity before side effects

Consider “Add ‘two curlews’ to Marsh in Field Notes.”

1. Resolve the notebook within the active account. If two match, use [parameter disambiguation](https://developer.apple.com/documentation/appintents/intentparameter) with safe distinguishing detail, such as “Marsh, Personal” and “Marsh, Survey Team”. If neither matches, let the person choose another destination.
2. Check the [authentication policy](https://developer.apple.com/documentation/appintents/appintent/authenticationpolicy) for locked invocation. The default can allow execution while locked. Require suitable authentication for sensitive operations and independently check write access just before committing. A device unlock alone grants no rights to a shared notebook.
3. If the destination implies unexpected sharing, present the audience and consequence before committing. Where appropriate, [OwnershipProvidingEntity](https://developer.apple.com/documentation/appintents/ownershipprovidingentity) gives the system ownership context for sensitive or destructive operations.
4. Persist once. Return a typed result for a subsequent shortcut step and concise [spoken feedback](https://developer.apple.com/design/human-interface-guidelines/siri), such as “Saved to Marsh. Sync pending.” Avoid reading the observation aloud unnecessarily. A cancelled interaction leaves no observation.

For a retry after an uncertain acknowledgement, reuse an operation identifier where the workflow supplies one. Deduplicating on text alone would erase genuine repeat sightings. Where an effect cannot safely be replayed, query its status or disclose uncertainty before trying again.

### Keep snippets small and repeatable

Apple’s [snippets guidance](https://developer.apple.com/design/human-interface-guidelines/snippets) limits the **custom view** to 400 points high. Keep the destination, action and consequence visible at larger text sizes. Label a confirmation **Share** when it shares. A result can link to the full observation. Provide enough spoken dialogue to work without the screen and enough visual context to work without audio.

The system may call [`SnippetIntent.perform()` repeatedly](https://developer.apple.com/documentation/appintents/displaying-static-and-interactive-snippets). Read current state there and render it. Place mutations in the original action or an explicit follow-up button's intent. A system redraw of “Observation added” must never append a second entry.

### Treat discovery as a data lifecycle

Select useful recent or pinned content. Index only safe display properties, update on rename, remove on deletion or loss of access and support rebuilding. Pair [Spotlight indexing](https://developer.apple.com/documentation/appintents/making-app-entities-available-in-spotlight) with an `OpenIntent` that resolves the same identifier. Test a cold start from a search result after revoking its share while offline. If a device cannot yet learn of revocation, an indexed excerpt may outlive access. Keep sensitive text out of the index from the outset. Once the revocation arrives, remove the entry and reject further attempts to open it.

[App Intents updates](https://developer.apple.com/documentation/updates/appintents) distinguish cross-device identifiers, cancellation and undo support from December 2026 **Siri AI Developer Preview** features such as custom tool intents. Adopt `SyncableEntity` only for genuinely stable cross-device identities. Gate newer protocols on the actual SDK and target. Keep a working app route independent of preview features, voice availability and search ranking.
