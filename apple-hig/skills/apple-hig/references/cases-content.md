# Documents, visualisation and web content

Adapt these proposed Field Notes cases to the product’s data, capabilities and user promises. Record actual observations separately.

## DOC-01 · Remove location from every exported representation

**Set-up**

A private observation has a geotagged image, a place-bearing filename, a map and a location in its preview.

**Action**

Export a report with location omitted. Open the delivered copy and inspect every offered export representation in a separate reader.

**Expected result**

The copy, filename, embedded metadata, map, preview and alternative formats reveal no omitted location. The source remains intact.

**Evidence**

Inventory the exported files and inspect metadata, rendered pages and previews against the known synthetic location.

Related chapters §12, §22.

## CHART-01 · Distinguish an unsurveyed morning from zero sightings

**Set-up**

Load Wetlands for 3–6 May with 4 sightings in 30 minutes, 0 in 10, no survey, then 6 in 60.

**Action**

Select 4 and 5 May using keyboard and VoiceOver. Switch from daily counts to sightings per surveyed hour.

**Expected result**

4 May reports zero and 5 May reports no survey. The count peaks on 6 May, the rate on 3 May. The overall rate is 6 per hour from 10 sightings in 100 minutes.

**Evidence**

Compare chart selections, spoken summaries, table values and independently calculated totals.

Related chapters §09, §23.

## MAP-01 · Reject a stale viewport response

**Set-up**

Use the Wetlands fixture with ten observations, eight displayable locations and a delayed query for the initial map region.

**Action**

Pan to a different region, deliver the new response first, then the initial response. Return to the full survey and raise the place card at large type.

**Expected result**

The old result cannot move the camera or replace newer results. The survey overview accounts for eight mapped sightings out of ten. Attribution is visible at the lowest resting position.

**Evidence**

Record camera bounds, request order, matching list and pin IDs, plus the card’s resting position.

Related chapters §04, §10, §23.

## WEB-01 · Complete a modal task across a native web boundary

**Set-up**

Open a web editor inside a native host with a keyboard, 320 CSS pixels of content width and a multiline draft.

**Action**

Move from the native toolbar into the editor, open its modal dialog, tab forwards and backwards, dismiss and return to the last draft line with the software keyboard visible.

**Expected result**

Focus stays inside the modal while open and returns to its initiating control on dismissal. Ordinary text reflows. The last line and action remain reachable without duplicated insets.

**Evidence**

Record the focus order and visible viewport with the dialog open, after dismissal and with the keyboard covering the lower screen.

Related chapters §04, §09, §11, §27.
