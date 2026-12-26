# 02 Navigation, selection and search

### Classify the relationship before choosing a container

Try describing how someone might get back. “Back to Wetlands” describes a parent. “Back to the list I had in Favourites” implies independent places. “Back to editing after choosing a date” describes a temporary choice. If Back would commit a change, the design is mixing navigation with a transaction.

| Relationship | Usual starting point | Telltale mismatch |
|---|---|---|
| A few stable, equally important places | [Tab bar](https://developer.apple.com/design/human-interface-guidelines/tab-bars) on suitable platforms | A plus tab creates a record or opens a sheet |
| A collection of destinations that grows, groups or reorders | [Sidebar](https://developer.apple.com/design/human-interface-guidelines/sidebars) with sections or disclosure | Users repeatedly open an overflow list to find their projects |
| One object leads to a child or related detail | [Navigation stack](https://developer.apple.com/documentation/swiftui/navigationstack) | Back returns to the root every time |
| People compare a list with the selected object | [Split view](https://developer.apple.com/design/human-interface-guidelines/split-views) | Wide views force repeated trips between two full-window pages |
| Properties of the current selection | Inspector or contextual panel | A selection change silently edits the previous object |
| Different views of the same data | Picker, segmented control, filter or sort command | Switching from List to Map creates another item on the Back stack |
| A short task with its own exit | Sheet or other scoped presentation, §03 | Browsing a series of records creates a tower of sheets |

A small utility can open directly on its one useful surface. A notebook with just a list and detail can start with a stack. Introducing tabs to make the app look complete creates empty destinations and an extra navigation choice.

### Keep places predictable

Tabs can represent Library, Favourites and a dedicated discovery experience. Give them short labels and recognisable symbols. Preserve each place’s path, query and viewport when switching among them. Show a useful empty explanation for Favourites before the first favourite exists. Keep badge meaning rare and actionable. A badge for every record count competes with the one failed upload that actually requires attention.

Choose a set of tabs that fits the available presentations without routine overflow. A fixed tab count is a poor cross-platform rule. A user-customisable destination and an app that unpredictably hides an empty tab have different consequences. Respect deliberate customisation. On iPad, consider the adaptable tab/sidebar style when both presentations describe the same places. For a customisable iPad tab bar, Apple suggests five or fewer default tabs to ease continuity with iPhone. For deeper trees, keep the sidebar shallow and show the next level in an adjacent pane. Highlight the current path in each visible pane. Use colour within the sidebar to carry a real category or state.

### Represent identity independently of geometry

The durable fact is that observation 921 belongs to notebook 7. “Third cell in the second column” is a description of one render. Keep identifiers in navigation state and resolve the latest authorised object on display. A path can contain typed values. A stack of heavyweight live model objects risks restoring stale snapshots or losing equality when a title changes. See Apple’s [navigation example](https://developer.apple.com/documentation/swiftui/bringing-robust-navigation-structure-to-your-swiftui-app) and [NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview).

For Field Notes, store the selected notebook, observation, optional subroute and scroll anchor per scene. Store the record itself in the shared data layer. Give the draft its own identity and base revision. On a narrow display the same selection reads as a path from Library to Wetlands to Heron. On a wide display it reads as three simultaneously visible selections. When the window widens, the detail is already open. Appending another detail route at this point creates the familiar “Back shows the same page twice” defect.

**A resize test.** Select Heron, open its photo, shrink the window, go back exactly once, then expand it. The observation is visible, the photo viewer is closed, Heron is selected in Wetlands and no new window opened. Repeat with an empty selection, a filtered-out parent and a record deleted remotely. A filtered row can be revealed by clearing a filter. A deleted record needs an explanation and an exit. These states deserve different UI.

### Route links through the same model

An external link, notification, widget, Spotlight result and in-app tap should converge on the same object-resolution logic. Treat an incoming identifier as a request to look up an object in the appropriate account. Recheck access and existence, handle an account mismatch without leaking a title, and choose a suitable scene. If the foreground editor is dirty, preserve it while resolving the link. For a document app another window may be appropriate. On a phone a return path to the draft may be clearer.

Build a coherent parent path for a cold launch. On a warm launch, avoid pushing an identical destination twice. When data is slow, render a meaningful resolving state. Only show “Observation unavailable” after the lookup has actually established that. Restore safe identifiers after relaunch and discard obsolete path components from the first invalid ancestor. Keep the rest of the scene usable.

### Search placement follows the first useful action

Apple’s [searching guidance](https://developer.apple.com/design/human-interface-guidelines/searching) and [search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields) distinguish exploring from finding a known item. On iOS, a standard Search tab can land on categories or suggestions. The separate button appearance suits immediate typing with the field focused. On iPad with only the software keyboard, avoid immediately focusing a dedicated search field if the keyboard would cover useful discovery content. A collection-specific field or toolbar search works better for “find in this notebook”. Avoid two search boxes with ambiguous scopes. A global entry can offer scope changes and filters.

- **Before a query**, identify the scope. “Search Wetlands” is useful until typing begins. Keep the active notebook or token visible afterwards. Consider who could see recent queries on a shared device.
- **While typing**, keep the text responsive, cancel obsolete lookups and reject late responses. Account, scope, query and filter revision all contribute to request identity. A delayed global result must not overwrite a narrower local result with the same text.
- **While browsing results**, keep suggestions visually distinct from matches. Surface why an item matched, such as a caption fragment. Retain the query when opening a result. Clearing text, clearing a filter and ending search are separate actions.
- **When nothing matches**, show the query and active restrictions with a direct way to broaden them. Distinguish “No results in downloaded notes” from a completed search of all notes. If remote search failed, keep local matches visible and explain the gap.

A decisive regression test sends “her”, then “heron”, then changes scope from All to Wetlands. Complete the three requests in reverse order. Only results matching the final request belong on screen. Test the same sequence after changing accounts and with an input method that composes a word over several keystrokes.
