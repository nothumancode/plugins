# Troubleshooting

- **Exit code other than 0:** the CLI's message is printed beside it. Fix the cause before retrying. If OpenAI refused the content, tell the user; don't reword the text to get round the refusal.
- **401:** the `openai` secret is missing `OPENAI_API_KEY`, or the key is no longer valid. Ask the user to update it in Modal. Never ask for the key in chat.
- **The connector call timed out:** the sandbox may still have finished. Look for the newest run with `modal volume ls speak` before starting again.
- **The download is refused with a 403:** this machine's network settings don't allow `*.w.modal.host`. Use the player link, and tell the user that allowing that host makes direct playback and attachments work.
- **Image `speak-tts` not found:** rebuild it with `rebuild-image.md`, in this folder, in the user's environment. Tell the user first. The same script updates mise and the CLI to their latest versions.
