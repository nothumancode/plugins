# Humanize

Use the model in your session to draft, review or revise prose. The plugin adds no scripts, model calls, hooks or servers of its own.

| Pick a skill | Codex | Claude Code |
| --- | --- | --- |
| [Write](skills/write/SKILL.md) | `$humanize:write` | `/humanize:write` |
| [Review](skills/review/SKILL.md) | `$humanize:review` | `/humanize:review` |
| [Revise](skills/revise/SKILL.md) | `$humanize:revise` | `/humanize:revise` |

## Brief the writer

Say who will read the piece and what happened just before it. If you have an example of the speaker's voice, distinguish it from the facts of the new situation.

> Write to my editor. She asked if the piece would be in on Friday. I can send the first half then. I still need permission to name one person. Use my last email for tone only.

[Voice guide](skills/write/references/voice.md) · [One crossing, three voices and other drafts](skills/write/examples/drafts.md)

## Ask for a reading

> Read the whole report. Show me where we sound as though we've made up our minds before we've shown the evidence. Tell me what to keep. Leave the file alone.

A review points to exact passages and explains their effect. The model can return JSON if requested. It cannot determine who wrote the draft.

[Patterns and counterexamples](skills/review/references/patterns.md) · [Reviews and sample JSON](skills/review/examples/reviews.md) · [Research and limits](skills/review/references/evidence.md)

## Set the scope of the edit

> Edit this message lightly. Keep the way I address my aunt, leave her words in Spanish and give me the text alone.

Ask for a critique followed by clean copy if you want both. Name the file and request an in-place edit if that is the intended result. Check the final text for any change in meaning before sharing it.

[Editing guide](skills/revise/references/repairs.md) · [Worked revisions](skills/revise/examples/revisions.md)
