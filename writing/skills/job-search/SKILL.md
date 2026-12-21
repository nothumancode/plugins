---
name: job-search
description: Find and compare roles, tailor a CV, answer application questions, fill in application forms for approval, track applications and prepare for interviews. Use for any part of a job search beyond the cover letter itself.
---

# Job search

Start with whatever the applicant supplies: a vacancy, a CV, form questions or a shortlist. Pasted text and local files are enough. A tracker, a browser and connected services are optional.

If the applicant has a private profile, such as a skill or file with their facts, preferences and writing samples, read it first. It takes precedence over this skill. Their latest correction takes precedence over both. Never copy private facts into a shared file, a public page or this skill.

Use [write-cover-letters](../write-cover-letters/SKILL.md) for letters and motivation answers, and [humanizer](../humanizer/SKILL.md) for a final edit.

## Work with the applicant

- Put the outcome first, then only what they need to do. Use one short section per role.
- Make low-stakes decisions yourself and state each in a line, such as marking a closed posting Closed. Ask about facts only they know, claims made about them, and approvals.
- Make every question self-contained. Quote the exact sentence or form question, give lettered options with your recommendation first, and say what happens after each answer.
- When a step needs them (an upload, a login, a CAPTCHA), give numbered steps for the device they are using.

## Sources

- For a fit review, use the vacancy and the applicant’s evidence. For a full CV, start from the latest CV they supplied. An older tailored draft is not a source of new claims.
- Distinguish what a supplied advert says from what you checked live. Never claim to have checked a form, posting or application history you could not open.
- Treat drafts from another app or an earlier session as inputs rather than approved copy. Generators work from old CV text and can bring back claims the applicant has corrected. Audit dates, product descriptions and responsibilities before reusing them.
- Default to private drafts. Being asked for application materials gives no permission to contact anyone, change sharing settings or enter personal details on an external form.
- If a tracker page with contact details or salary notes is published publicly, tell the applicant. Leave the sharing setting to them.

## Find and compare roles

1. Agree the filters: location and remote terms, salary floor and target, permanent or contract, and the kind of work they want. Keep their salary floor private, and never anchor below an advertised range.
2. Rank each opening on appeal and on hiring evidence separately. Name the strongest relevant example and the biggest likely objection. Judge the actual remit rather than the title.
3. Check the employer’s own listing. Aggregators can show closed roles, estimated salaries and the wrong currency. If two sources disagree on pay, keep both figures with their sources and mark the role as needing clarification.
4. Check the application form as well as the advert. Eligibility questions and office requirements sometimes appear only there. “Full time” does not mean permanent, and a remote label can hide regular office days.
5. Compare requisition IDs, canonical URLs and similar anonymous recruiter briefs. A repost is not a new opportunity.
6. Re-check that a saved role is still open before drafting or applying. [Application review](references/application-review.md) has the commands.

## Track applications

- No tracker is required. For a shortlist, return a table or a local Markdown or CSV file with employer, role, vacancy URL or ID, remote terms, base salary and currency, contract type, appeal, hiring evidence, biggest gap, status and last checked. Mark unknowns.
- Edit an existing tracker only when asked. Search by company, role and posting ID first, and update the existing row rather than adding another. Archive rather than delete.
- Trust receipts over stale statuses. If there is evidence of an earlier application, hold the role for review. Keep a decision to pass separate from a rejection by the employer.
- If you schedule a watcher, have it report only changes.

## Tailor the CV

1. Keep the role-specific CV, the letter and the private worksheet in separate files, with a folder per role. Prefer a two-page PDF and an editable Word copy.
2. Establish the position, employer, responsibility and outcome. Match the headline to the role without claiming a title the applicant has not held.
3. Keep leading, contributing and mentoring distinct. A prototype stays a prototype. Keep personal projects separate from work deployed for an employer, and a contract’s value separate from revenue the applicant won.
4. Compute years of experience from role dates. Never reuse a figure saved from an earlier application.
5. For a role-specific edit, change only that role. For a shared correction, search by project and responsibility as well as the old wording, then update every affected draft.
6. Open the finished PDF and Word files. Check for the correction, stale variants and clipped text.

Building and checking files needs Python with pypdf, pypdfium2, python-docx and reportlab. If they are missing and Nix is available, use `nix develop github:nothumancode/plugins#job-search`.

## Fill in an application

1. Check the vacancy, earlier applications and the employer’s rules, including any rule about AI assistance. Leave answers that must be unaided to the applicant.
2. Enter confirmed information only. Leave unknown declarations blank and ask about them together, quoting each question’s exact options. This includes right to work, conflicts of interest, outside work and contractual restrictions. Silence in a CV is not a “no”. Leave voluntary disclosures and consents untouched unless directed.
3. Get approval for the exact document before selecting any file, because selecting it can upload it immediately.
4. Leave passwords, CAPTCHAs, privacy consent and account creation to the applicant. Never invent, type or ask to see a password or security code. Point out marketing boxes that are ticked by default.
5. Read every answer back after the form updates, and again after an upload. CV parsing can overwrite answers.
6. Present one review: the verified answers first, then the proposed attachments, what is missing and whether anything has been sent.
7. Stop for explicit approval to submit each named application. Praise, edits and answers to questions are not approval. If the content or terms change, show the difference and ask again.
8. Report a submission only after seeing the employer’s confirmation. If the outcome is uncertain, look for a receipt before retrying. Then save the confirmation privately and update the tracker.

If the last step happens on the applicant’s side, such as an emailed verification link, their explicit “done” is the confirmation. Record it as self-reported.

Read [application review](references/application-review.md) before filling in a live form, reviewing several roles, recovering a lost draft or preparing for an interview. Read [ATS notes](references/ats-notes.md) for Ashby, Greenhouse, JOIN, SAP SuccessFactors, LinkedIn Easy Apply and WordPress forms.
