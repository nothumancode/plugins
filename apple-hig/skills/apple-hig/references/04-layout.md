# 04 Layout that survives change

### Compose in reading order

Look at a screen for a second, then hide it. What was the subject? What action seemed available? What looked related? In a notebook, “Wetlands” should read as the current place, “Heron at East Pool” as the item and “Saved on this device” as its status. When all three use the same large weight and sit in separate rounded boxes, the design asks the reader to infer the relationship.

Apple’s [layout guidance](https://developer.apple.com/design/human-interface-guidelines/layout) gives alignment, grouping and disclosure distinct jobs. Establish one leading edge for related labels. Align numerical values for comparison. Align text to a meaningful baseline beside a symbol. Put a larger gap between unrelated groups than between a field and its error. Add a divider when the grouping remains ambiguous. A bordered container earns its space when the group can be selected, moved or understood as a distinct object. Repeated containers inside a list often waste the room needed for a second line of text.

**A concrete row redesign.** A narrow observation row contains a thumbnail, species, time, location, author, number of photos, a favourite star and sync status. The researcher needs to distinguish two entries for the same species. Keep species and identifying time or location prominent. Put the second discriminator on a separate line, reserve space for a real sync problem and move routine camera metadata to detail. Preserve a frequently used favourite action as an independent control. A table comparing submissions by author may require the opposite emphasis. Identify the decision each row supports.

### Work through a width budget

Suppose an **illustrative** list row receives 360 points of usable width after the list applies its margins. The measured thumbnail occupies 52 points, the gap after it 12, a trailing favourite target 44 and its preceding gap 12. That leaves 240 for text. The measured title needs 176 and the time needs 72. Even before another gap, they cannot fit on the same line. This is a geometry problem. Reducing font weight or shortening a translated date until the row happens to fit only repairs one fixture.

| Available arrangement | What moves | What stays legible |
|---|---|---|
| The title and time both fit with separation | Set them on the same baseline, with a quieter location line beneath | Title and timestamp remain visually distinct |
| The available 240 points in this example | Place time on the second line with location if both fit | The title keeps its useful words and the favourite retains its activation area |
| Accessibility type or a still narrower pane | Give labels the full row width, move secondary metadata below, and reconsider the thumbnail | The identity, consequential state and actionable controls remain reachable |
| Wide comparison table | Separate time and location into labelled columns | Values align across many records and retain sortable meaning |

Use the framework’s measured sizes at runtime. The numbers above explain one decision and are deliberately absent from the implementation in §10. The test is to vary the proposal one point either side of the transition and confirm the row still identifies the right sighting. Repeat with a right-to-left interface and a multi-line warning. If the design needs more vertical space, verify the selected item remains visible when that row expands.

### Make the layout respond to its container

A display’s physical size is a poor proxy for the space a child receives. A wide iPad can have a narrow detail pane. An iPhone can gain room as it unfolds. A Mac window can cross a display boundary. At one width the English version can fit while the German version needs two lines.

1. Establish the minimum useful content, including a recognisable label, current value, primary operation and any consequence of acting.
2. Start with native container margins, control sizes and spacing. Read the actual proposed size or use content-driven layout. Use size classes for broad structural changes where appropriate.
3. At the first sign of pressure, allow text to flow. Move trailing metadata below the title, turn a horizontal action row into a vertical group or move secondary commands to a menu.
4. When two panes can no longer support their jobs, collapse navigation while retaining selection. When space grows, add comparison or context where useful. Limit prose to a comfortable column with a readable content guide.
5. With short height, make long content scroll and keep the active control reachable. An empty area below a short form is preferable to spreading fields so far apart that their relationship disappears.

In SwiftUI, [ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits) tries candidates in order along the specified axes and falls back to the last candidate. A label that silently truncates can convince a compact candidate to accept a width that loses meaning. Give the decisive text its intrinsic width for that candidate, then supply a genuinely wrapping last alternative. Inspect the largest accessibility sizes. In a live editor, swapping entire branches can recreate controls and lose focus. [AnyLayout](https://developer.apple.com/documentation/swiftui/anylayout) can change the arrangement while retaining subview identity. For custom alignment or a wrapping group, use [Layout](https://developer.apple.com/documentation/swiftui/layout) and account for unspecified proposals, spacing, baselines and layout direction.

With Auto Layout, constrain to the relevant view’s guides, use intrinsic content size and allow multiline labels. Content hugging determines which view expands first. Compression resistance decides which yields under pressure. Giving every label required resistance can create an unsatisfiable layout. A single optional gap can yield before an important value does. Use the [readable content guide](https://developer.apple.com/documentation/uikit/uiview/readablecontentguide) for long text, and test both an oversized window and the shortest possible string. A large blank space between a label and value can make a form harder to scan.

### Assign responsibility for every edge

| Edge | What may extend beneath it | What must remain usable |
|---|---|---|
| Status area, camera housing, window controls | Background or expendable image detail | Titles, buttons and required information |
| Floating toolbar or tab bar | Scrollable content during motion | First and last items at their resting limits, indicators and on-screen controls |
| Sidebar or inspector | Decorative continuation of a wide image | A face, annotation, chart legend or map attribution |
| Software keyboard and suggestions | A background that can safely crop | Insertion point, validation message, next field and way to submit |
| Home indicator or system gesture region | Colour and artwork | Distinct actions with room to activate safely |

A safe area is local to a particular container. Before adding padding, inspect what the host already reserves. Put a composer in a safe-area inset, a system bar or a keyboard-aware layout. An overlay that merely paints above the list may hide its last row. Adding the full keyboard height again to an already adjusted view creates a different defect. Test floating and docked keyboards, split layouts and hardware input. See §11.

Rich backgrounds can extend behind a sidebar. If extending the actual photograph would obscure its subject, use the system background extension effect where available. It can mirror the edge to maintain visual continuity. For a scientific photograph, restrict this effect to decoration outside the inspected image. An apparent extra bird in a reflected margin would be misleading.

### Choose a collection that serves the comparison

[Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) help people scan words and compare fields. [Collections](https://developer.apple.com/design/human-interface-guidelines/collections) make sense when image recognition or spatial arrangement does more work than the title. A timeline with variable-length notes benefits from a list. A contact sheet of photographs benefits from a grid. A Mac review queue benefits from sortable columns with descriptive headings and stable selection. In compact space, preserve the fields needed to distinguish entries even if secondary columns disappear.

Use stable model identifiers across updates. Generating a fresh identifier every render can move focus, break transitions and make the list appear to replace every row. Using offsets as identity after sorting can attach a favourite toggle to the wrong photo. Reserve the image’s aspect ratio while decoding. On reuse, ensure a late thumbnail still belongs to the expected item. A nil or failed image needs a stable fallback that preserves the row’s action and name.

Give selection, keyboard focus, hover and edit mode separate meanings. A pointer passing over a row should rarely replace a selection. While filtering a multi-selection, state whether hidden selections remain included. Show the count and offer a way to inspect or clear it before a bulk action. Reordering within a manually sorted collection is meaningful. Under automatic sorting it may immediately undo itself. Offer a manual order mode or explain the active sort.

### Preserve the reading position

Follow [scroll view conventions](https://developer.apple.com/design/human-interface-guidelines/scroll-views). Keep one primary scroller per axis where possible. A horizontal gallery inside a vertical article can work if direction locking, focus and alternatives are predictable. Two vertical regions that compete for the same drag often trap people. Leave a perceptible continuation when more content exists.

Anchor a refreshing feed to a stable item and, where possible, its relative position. If that item disappears, choose an adjacent survivor. When new entries arrive above a reader, offer “5 new observations” without moving them. Auto-follow an active log only while the person is already at its live edge. Test a reload during momentum, at the bottom, while inspecting an old entry and while VoiceOver is focused on a newly displaced row.
