# Example reviews

The passages are fictional. The reviews show how much to say for each request. Use the user's requested format.

## A short reply that works

**Draft**

> Could you bring the blue folder? I left my copy on the train. Again.

**Request** — Does this sound formulaic? It is a text to my brother.

**Review**

> I'd keep it. He knows which folder to bring, and “Again.” lets him in on the joke.

## Two different kinds of problem

**Draft**

> In an ever-changing world, flexibility is key. The library is extending its weekend hours to meet the evolving needs of our community. From 3 May, the reading room will stay open until 7 pm on Saturdays. This proves the new hours will bring more families through the door.

**Request** — What needs work in this notice?

**Review**

> Lead with “From 3 May”. Someone planning a visit has to get past two sentences before they learn which room is open and when. The second sentence could also leave them expecting longer hours on Sundays.
>
> “This proves” claims evidence about attendance. The notice gives a schedule. Cut that prediction unless you have attendance data to discuss.

## Long-range repetition

**Extracts from a report**

> **Opening**
>
> Returns take up to six weeks. We need to know where they wait.
>
> **Receiving**
>
> The team scans each box on arrival. This is a crucial step in the returns journey.
>
> **Inspection**
>
> A technician checks for damage. This is a crucial step in ensuring quality.
>
> **Findings**
>
> Of the 18 boxes we followed, 14 waited at least nine days for inspection.
>
> **Conclusion**
>
> Each of these steps plays a vital role in an efficient returns process.

**Review**

> The opening asks a good question. The conclusion drops the answer. Move the figure about the 14 boxes up to the opening or give it the last line. Keep “Of the 18 boxes we followed” so readers can judge the sample.
>
> “This is a crucial step” appears in both Receiving and Inspection. Neither instance explains the wait. Cut both unless you can describe a delay at that step. The headings already let readers find the two stages.

## Ambiguity with consequences

**Draft**

> Once Lee showed Ari the letter, he agreed to withdraw the complaint.

**Review**

> Who agreed to withdraw the complaint, Lee or Ari? Both readings fit. Use the person's name in place of “he” once you confirm it. The sentence only records an agreement, so keep “agreed to”.

## Two apparent signals worth keeping

**Draft**

> Each room had a cot. Each room had a basin. Each room had a card on the wall telling you what to do if the baby stopped breathing.

**Review**

> I'd keep the repetition. By the third sentence I was expecting another piece of furniture. The card changes how I read the room.

## Polished prose that never answers the question

**Context** — The team asked whether a small shop should keep paying for Saturday delivery. The writer has no figures yet.

**Draft**

> Saturday delivery gives customers a choice. Running a Saturday service also costs money. The key is finding a balance that works for the shop and its customers.

**Review**

> **Missing decision.** “The key is finding a balance” gives the owner the same question they started with. Which orders would the shop lose if it stopped delivering on Saturdays? Say what you'd need to compare the income from those orders with the cost of the service. If you can't answer yet, say so.

There is little to fix in the grammar. The reader is missing the reasoning.

## A repair that would promise too much

**Context** — A supplier has asked to be paid early. The person replying can forward the request to accounts.

**Draft**

> Rest assured, your valued partnership is of the utmost importance to us. I can forward the request to accounts today.

**Review**

> **Reassurance without an answer.** The supplier is waiting for a decision about payment. Lead with “I can forward the request to accounts today.” If you know when accounts will decide, include that date. The offer to forward the request gives you no basis to promise a payment date.

## Two endings that look alike

**Draft**

> The theatre took out the last row, leaving room for six wheelchairs. It hung a new sign by the door, showing its commitment to access.

**Review**

> Keep “leaving room for six wheelchairs”. Anyone planning a visit can use that detail. The phrase “showing its commitment to access” asks us to admire the theatre and leaves out what the sign says. Give the wording if you have it. Otherwise end the sentence at “door”.

## An agent asks for JSON

**Source**

> The test ran on one laptop, demonstrating that the patch works on all devices.

**Response**

```json
{
  "findings": [
    {
      "location": "Only paragraph",
      "excerpt": "demonstrating that the patch works on all devices",
      "issue": "Overclaim",
      "effect": "A trial on one laptop leaves other devices untested.",
      "repair": "Keep the test conditions. State the result on that laptop only if it was recorded."
    }
  ]
}
```

Use a supplied schema in preference to this example. Excerpts must be literal substrings. Use headings and nearby words to disambiguate repeats. Never guess line numbers or byte offsets. If there are no findings, return an empty collection in the requested format.
