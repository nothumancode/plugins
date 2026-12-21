# Applicant tracking systems

Use these observations with [application review](application-review.md). Systems change and employers customise them, so check the live form first. Every form still needs approval for each file and for submission.

## Ashby

- The CV field is `#_systemfield_resume`. A separate “Autofill from resume” control rewrites answers already entered, so avoid it.
- Yes/No questions are pairs of submit-type buttons. Click the exact button and read `aria-pressed` back.
- Many forms have no cover letter field. If there is an optional “Why are you interested?” box, use the approved letter’s body without the greeting or sign-off, and show the applicant that exact text. Ask where they found the role if the form requires it.
- Submit with `.ashby-application-form-submit-button`. Success shows “Your application was successfully submitted!” at the same URL.

## Greenhouse

- Dropdowns are react-select comboboxes. For long lists, type and then click the one exact `[role=option]`. Read the displayed selection back.
- The attachment fields are `#resume` and `#cover_letter`.
- The first submit can trigger an emailed eight-digit code. Once the applicant has entered it, check the fields and attachments again before submitting once more. Success is `/jobs/<id>/confirmation`.

## JOIN

- Follow the listing’s Apply link, because the apply ID can differ from the job ID.
- The steps run: email, CV upload, CV preview, personal information, professional links, work authorisation, expected salary, availability, review. No later question appears until a CV is attached, so approval for the CV comes first.
- Country can default to the United States and the dialling code to +1.
- Choice cards can move to the next step as soon as they are clicked. Check the location after each click.
- Salary can be **monthly** and gross. The review page may show a different currency symbol from the question. Point this out before approval.
- “Confirm & apply” also accepts JOIN’s terms. The application stays pending until the applicant opens the emailed verification link. Entering the email again to check the status sends another login link.

## SAP SuccessFactors

- A candidate account is required before the form appears. Fill in only the name, email and country. The applicant enters both password fields, completes the CAPTCHA, accepts the data protection notice and creates the account. The CAPTCHA token expires after about two minutes, so leave these steps until they are ready. A job notification box can be ticked by default.
- After sign-up the site opens “My Profile”. Return to the vacancy’s application URL and choose “Expand all sections” before listing the questions.
- **Attach the CV before entering answers.** Parsing it re-renders the form. It can wipe job-specific answers, links and the state field, and add incorrect employment and education rows. Remove those rows and read every field again.
- Dropdowns are comboboxes with a separate button that opens the list. Options exist only while the list is open. Read the value back.
- For the UK, State/Province may offer only “No state specified”.
- Employers add their own questions here, such as sponsorship, previous employment with the group and outside business interests. Quote the exact options to the applicant.
- “Apply” submits. “Save” stores a draft.

## LinkedIn Easy Apply

- The applicant signs in themselves.
- Forms have one page or several. Next and Back do not submit, so step through once and collect every question before asking.
- The CV list preselects the most recent upload, which may be tailored to another job. Select the approved file and confirm its name.
- Screening answers are prefilled from earlier applications. Recalculate years of experience from the CV.
- There is usually no letter field. Leave the “Follow” checkbox as it is unless directed.
- Read “Review your application” before submitting. The receipt says “Your application was sent to <company>!”, or the job page shows “Application submitted”.

## WordPress and Contact Form 7

- The vacancy’s “Apply now” link opens a modal, often `#form-modal`. Work only within the form inside it.
- The modal can be transparent while its fields report a width. Check its opacity, and use `document.elementFromPoint` to confirm the submit button is reachable.
- A completed upload shows the filename and “100%”. Success usually redirects to a thank-you page. Save the URL and text.
