# 23 Charts, maps and spatial data

Which morning had the most sightings? Which had the highest rate per hour? Those questions sound interchangeable until someone uses the result to plan a survey. A clear chart can still send the team out on the wrong morning if it hides the denominator.

### Start with a dataset whose answer is known

The following fictional Field Notes fixture covers four scheduled mornings at Wetlands. Each sighting is recorded as one observation. The dates are local to the survey site.

| Survey date | Minutes surveyed | Sightings | Sightings with a displayable location | Sightings per hour |
|---|---:|---:|---:|---:|
| 3 May | 30 | 4 | 3 | 8 |
| 4 May | 10 | 0 | 0 | 0 |
| 5 May | No survey | Unknown | Unknown | Undefined |
| 6 May | 60 | 6 | 5 | 6 |

The team logged **10 sightings in 100 minutes**, equivalent to **6 per surveyed hour**. Compute the combined rate from the totals. The mean of the three daily rates is about 4.67 per hour. That gives each morning equal influence, including the ten-minute visit. Label the chosen statistic so someone can tell which comparison they are making. The highest count was on 6 May, the highest rate on 3 May. Neither comparison establishes an underlying change in wildlife abundance.

Give the chart a title that specifies the measure, such as **Sightings per surveyed hour**. Include the site, interval and active filters. An accompanying summary might read “The rate peaked on 3 May. No survey took place on 5 May.” Keep the missing day in the time domain. A zero-height bar and an absent bar can look identical, so explicitly label the zero and mark the unsurveyed interval.

### Choose marks by the comparison

Apple’s [charting guidance](https://developer.apple.com/design/human-interface-guidelines/charting-data) starts with the information people need to find. For this dataset, use the following choices as a starting point.

| Question | Encoding | Potential misreading |
|---|---|---|
| How many observations were made each day? | [Bars](https://developer.apple.com/documentation/charts/barmark) against a common zero baseline | A cropped baseline exaggerates differences in length |
| How did a continuous sensor reading vary? | A line with time on the horizontal axis and a labelled unit | Joining segments across an outage implies continuous coverage |
| Is effort associated with sightings? | Points with duration and count on separate axes | Overlapping observations can appear to be a single sample |
| Which exact entries produced a total? | A filtered table or list beside the summary | A chart alone can hide missing or duplicate source records |

Fix comparable scales across adjacent panels when people need to judge magnitude. For a line showing a narrow temperature range, a clearly marked nonzero lower bound may reveal useful variation. Use [axis labels and grid lines](https://developer.apple.com/design/human-interface-guidelines/charts) sparingly and prefer familiar intervals. When space contracts, reduce tick density before trimming the plot to an unreadable sliver. On Apple Watch, a summary with a route to detail can serve better than a miniature interactive chart.

For a time axis, bucket observations with the survey calendar and time zone. Advance by calendar days across daylight-saving boundaries. Build the expected buckets before assigning measurements. Keep missing values distinct from zero, invalid and withheld values. A line renderer may connect the remaining points when missing samples are filtered out. Split the series into contiguous runs where a break carries meaning.

### Support exploration without requiring precision

Use [Swift Charts selection](https://developer.apple.com/videos/play/wwdc2023/10037/) to inspect a day, resolving the selected coordinate to the intended bucket. Selecting 5 May should explain the gap. Snapping silently to the nearest observed day changes the question. Preserve selection by date and site through resizing. If filtering removes the selection, clear it and update the summary. Keep a selected value’s annotation inside the plot or in a stable detail area.

Give VoiceOver the chart’s purpose, series, units and useful values. Verify the default Swift Charts output, including Audio Graphs. For a custom renderer, an [accessible chart descriptor](https://developer.apple.com/documentation/accessibility/representing-chart-data-as-an-audio-graph) can express axes and data series. Format numeric descriptions with units. Avoid duplicate stops for decorative grid lines and tick text. Pair series colours with symbols or direct labels. Offer keyboard and Switch Control navigation through meaningful groups and an accessible list for exact readings.

### Preserve geography and privacy

The fixture has ten observations and only eight displayable locations. A map caption of **8 of 10 sightings shown** explains why the list is longer. Filter for authorised observations first, then determine which coordinates may be shown. A public view may require a different aggregate. Even a count of withheld sightings can reveal a protected site.

Use [MapKit camera state](https://developer.apple.com/documentation/mapkit/mapcameraposition) to distinguish the initial fit from a person’s chosen region. Keep the camera still when a background refresh arrives after a pan. If a query depends on the viewport, offer **Search This Area** or refresh at the end of movement. Discard any late response for a region the person has already left. Provide an explicit route back to the survey or to the user’s position where authorised.

Follow [Apple’s map guidance](https://developer.apple.com/design/human-interface-guidelines/maps) for selection, contrast and attribution. Keep the selected point visible as a place card rises. Check Apple’s logo and legal link when the card is at its lowest resting position. Avoid permanently covering either one. Group colliding annotations with [MapKit clustering](https://developer.apple.com/documentation/mapkit/mkannotationview/clusteringidentifier) where supported, and expose the members as a list for sites with identical coordinates. A cluster represents observations at the current zoom. Its size alone cannot establish density.

For a measured position, [horizontalAccuracy](https://developer.apple.com/documentation/corelocation/cllocation/horizontalaccuracy) describes an uncertainty radius in metres. A negative value indicates an invalid position. Distinguish measured uncertainty from a deliberately generalised location. Avoid broadcasting a precise pin through directions, a deep link or an exported file after showing only a broad area onscreen.

**Acceptance run.** Select 4 May, then 5 May, with VoiceOver and keyboard access. Confirm zero versus no survey. Switch between counts and rates and check that the leading day changes. Pan away, deliver an older network response and expand a place card at the largest text size. Verify selection, camera position, attribution and the eight mapped observations against the same authorised records in the list.
