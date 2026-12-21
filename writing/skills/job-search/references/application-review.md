# Live forms, reviews and interview preparation

Use whichever browser tool is available. These notes describe what to check rather than a particular tool’s commands.

## Check a posting is still open

- **Ashby:** `curl -s "https://api.ashbyhq.com/posting-api/job-board/<org>?includeCompensation=true"` returns every live posting. Read `title`, `location`, `isRemote`, `jobUrl`, `publishedAt` and `descriptionPlain` under `jobs[]`. A role missing from the list whose old URL says “Job not found” is closed.
- **Greenhouse:** `https://boards-api.greenhouse.io/v1/boards/<org>/jobs/<id>` returns the advert as HTML-escaped `content`. For boards on `job-boards.eu.greenhouse.io`, read the job page, which also lists the form’s questions.
- **LinkedIn:** `curl -s -A "Mozilla/5.0" https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<id>`. “No longer accepting applications” means closed.
- **Other systems:** open the employer’s careers page. An aggregator page can outlive the job.

Record the date and the source you checked. Keep a closed role’s drafts and history, and change its status.

## Capture one draft per vacancy

1. Work on one vacancy at a time. Confirm the URL and heading match the intended role. If the form is in a modal, open it from that vacancy and look only at the visible modal.
2. Pair each visible question with its control by label or accessible name. Record the exact question, whether it is required, the control type, the choices and the current answer. Ignore hidden templates.
3. Fill in text fields, then read the value back. Do not use Enter to advance, because it can submit the form.
4. In searchable lists, click the exact visible option and check the selection after leaving the field. Check the phone dialling code separately from the country of residence. For toggles, read `checked` or `aria-pressed`. An unselected option can still have a value.
5. Tell a CV autofill control apart from the real attachment field. Use the form’s labels.
6. Save the labelled answers and the upload state in a private file for that role after each step. Leave out page dumps, hidden tokens and security codes. If you correct a live answer, correct the saved copy too.

## Attach an approved file

Use a supported file picker or upload tool, or ask the applicant to attach the file. Never use an external file host. If the only route is the page’s own file input, rebuild the approved bytes as a `File`, compare its SHA-256 with the original, assign it through `DataTransfer` and dispatch bubbling `input` and `change` events. Send a large file in chunks of about 20,000 base64 characters.

Wait for the upload to finish. Confirm the filename and check that no field is marked invalid. Then read every answer again.

## Submit after explicit approval

1. Compare the fields and attachments with the approved review.
2. Confirm the submit button is visible and under the pointer. A transparent modal can still report full-width fields.
3. Write down the attempt before clicking, so a timeout cannot cause a duplicate.
4. If an emailed security code is requested, the applicant enters it on the employer’s page or in a masked prompt. Do not accept it in chat. The code request is not a receipt. Check whether the form submitted itself before clicking again.
5. Save the confirmation text and URL.

## Resume after an interruption

Check the open tabs before reopening anything. Compare the vacancy and questions with the saved record, and restore only empty fields that still match. Stop if an answer differs or a new required question appears.

Never repeat a file selection, consent or submission during an unapproved recovery. If the exact file and submission were already approved, look for a receipt first. Then rebuild the form, check that it equals the approved review and submit once.

## Correct imported drafts

1. Identify the approved version and save a copy before editing.
2. Apply each correction against the exact old text, and fail loudly if that text is missing.
3. Show the changed lines.
4. Render the PDF and Word files from the corrected version, then search the extracted text for stale wording.
5. Check whether edits in a tracker sync back to the app that made the draft. If it can regenerate the page, correct the source or keep a local copy.

## Review several roles together

1. List each role, document type and file in order. Leave private notes and unused letters off the list. Use this one list for the review PDF and the attachment ZIP.
2. In the review PDF, put the answer pages first, then the attachments, with bookmarks and page references taken from the actual page counts. Mark it as unsuitable for upload. Render the answer pages and look for clipping.
3. In the ZIP, include exactly the individual files. Compare their bytes with the originals and run `testzip()`.
4. When revising a batch, compare it with a copy taken immediately before the edit. Only the intended files should differ.

## Prepare for an interview

- Start from the employer’s advert, the application that was sent and any open questions. Read the CV that employer actually received. Flag any claim that has since been corrected.
- Cover the company in a few lines, the role, a short introduction in the applicant’s voice, requirements matched to evidence, and questions to ask.
- Mark facts only the applicant knows as “prepare”. Do not invent them.
- If they will read it on a phone, build a single-column PDF of about 112 × 235 mm.
