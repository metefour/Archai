# Automatic upload workflow (Higgsfield)

Goal: the skill uploads the user's images by itself. The user should never
have to download and re-upload a file by hand, except as a last resort.

## Step 1: Try the automatic upload (always first)

1. Prepare the image in the workspace (crop, fix, rename, e.g. `view01_crop.png`).
2. Call `media_upload` with the filename. It returns an `upload_url` and a `media_id`.
3. In the workspace shell, run the PUT:
   `curl -s -o /dev/null -w "%{http_code}" -X PUT -H "Content-Type: image/png" --data-binary @<file> '<upload_url>'`
4. If the result is `200`, call `media_confirm` (type `image`, the `media_id`) and continue.
   Do the same for every pass (lines, materials) in one batch with `files[]`.

## Step 2: If the network blocks it (one-time setup)

Sign: curl exits with code 56 / `000`, and the proxy reports
`upload.higgsfield.ai:443 — connect_rejected, HTTP 403`.

This means the user's Claude network allowlist does not include Higgsfield.
Tell the user once, in plain words:

> To let me upload your images to Higgsfield automatically, allow these
> domains once in Claude: **Settings → Capabilities → allowed domains**
> (on Team/Enterprise plans your admin does this in Organization settings):
> - `upload.higgsfield.ai` (sending your images)
> - `d8j0ntlcm91z4.cloudfront.net` (downloading finished renders for the geometry check)
> - `d2ol7oe51mr4n9.cloudfront.net` (reading back uploaded images)
>
> Say "done" when it's added and I'll continue automatically.

After "done", retry Step 1 with a fresh `media_upload` call.

## Step 3: Fallback so the work never stalls

If the user can't or doesn't want to change the setting right now:

1. Send them the prepared file with `SendUserFile` (so they upload the
   fixed/cropped version, not the original).
2. Open `media_upload_widget` (type `image`) as the only tool in that turn.
3. Continue with the `media_id` the widget returns.

Mention in one line that the one-time setting in Step 2 removes this step
for every future render.

## Notes

- The device shell on the user's computer follows the same allowlist, so it
  does not get around the block.
- Never relay image bytes as base64/text, and never upload through the
  Higgsfield website.
- Downloading results (for the drift check) needs the CDN domain above. If
  it is blocked, view results in the widget and skip the automatic drift
  score, saying so.
