# Gemini engine (alternative to Higgsfield)

Use only when the user asks for Gemini instead of Higgsfield (for example
they have a Gemini subscription and no Higgsfield account). Higgsfield with
Nano Banana 3 stays the default (`models.md`).

Everything before generation is unchanged and runs locally in Claude: input
type, program, image check, numbered surfaces, material questions, scene
questions, close-shot frames, prompt writing. Only the "generate" step moves
to the Gemini website.

## Route 1 (preferred): Claude in Chrome drives the Gemini website

### Setup check
1. Check that the Claude in Chrome tools are available (load them with one
   ToolSearch call; see the chrome-browser skill if it is listed). If they
   aren't, tell the user in two lines: install the Claude in Chrome
   extension, open Chrome, make sure it's connected, then say "done". Until
   then, offer Route 2 so work doesn't stop.
2. Open a **new tab** on `https://gemini.google.com`. If Gemini asks the
   user to sign in, or shows a "verify you are human" check, ask the user
   to do it in their Chrome, then continue. Never type passwords or solve
   such checks.

### Prepare the files
- The upload tool takes files from the session's working folder
  (`/home/claude/...`), at most about 3.8 MB per upload call. Save prepared
  images there as high-quality JPEG (quality 92–95; 2K fits easily). If a
  file is still too big, resize to 2048 px on the long side.
- Name them clearly: `view01_input.jpg`, `view01_style_ref.jpg`,
  `shot1_frame.jpg`.

### Generate on the website
Gemini's website changes over time, so read the page each time (find /
read_page) instead of relying on fixed positions, and take a screenshot
before acting when unsure.
1. Start a new chat and choose image creation (the "Create images" tool or
   its current equivalent). Choose the highest-quality image model the
   user's plan offers. Don't hard-code a model name; if several are shown,
   prefer the newest Nano Banana / "Pro" / "Thinking" option.
2. Find the page's file input and upload the prepared image(s) with the
   upload tool (do not click the upload button: a system file picker can't
   be operated). Upload in the same order the prompt names them.
3. Paste the prompt. Because Gemini has no settings fields, put the settings
   in plain words at the top of the prompt: "Aspect ratio 3:2, high
   resolution", and name image roles in words: "The first image is the 3D
   model view: keep its geometry and camera exactly. The second image is a
   style reference only."
4. Send, then wait. Check the page every 10–20 seconds until the image is
   shown or an error appears (up to about 3 minutes).
5. If Gemini refuses or flags the prompt, rewrite it in plainer, neutral
   wording once (as in `close-shots.md`, section 3b) and tell the user.

### Check and deliver
- Take a screenshot of the result and look at it: compare with the model
  view (geometry, openings, counts) and run the anti-CG checklist from
  `realism.md`. Tell the user what you checked by eye.
- Full-size file: Gemini offers a download button. Downloading saves a file
  to the user's computer, so **ask first** each time ("Download the render
  `<name>` from Gemini to your Downloads folder?") and only click after a
  clear yes. If the user's Downloads folder is connected to this chat, the
  file can then be brought into the workspace for `drift_check.py`;
  otherwise the user can attach it to the chat.
- Follow-ups (edits, options A/B/C, close shots, variants): continue in the
  same Gemini chat so it keeps context, uploading any extra files the same
  way. Start a new Gemini chat for a new view or project.
- Save in the scene card: engine "Gemini (website)", the Gemini chat link,
  the prompt used and which result was approved.

### Limits to tell the user once
- Slower than Higgsfield (about a minute of clicking per render on top of
  Gemini's own time).
- The automatic geometry score needs the downloaded file.
- Gemini's free tier has limited image quotas; paid plans have higher ones.

## Route 2 (fallback): Gemini pack, copy and paste

When the browser isn't available, the user doesn't want Claude to control
their browser, or something on the website blocks automation:
1. Send the prepared image(s) with SendUserFile, named in upload order.
2. Give the prompt in one copyable code block, settings in words at the top.
3. Three steps: open gemini.google.com → choose image creation → attach the
   files in this order and paste the prompt.
4. Ask the user to send the result back to the chat; then run the checks
   (`drift_check.py` works directly on an attached file) and continue.
