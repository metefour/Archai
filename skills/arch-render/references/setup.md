# First-run setup (run before the first render, and whenever an upload fails)

A skill cannot change Claude's settings by itself. So on first use the skill
checks what is missing and walks the user through it, one item at a time,
before any render. Keep it short and friendly; show only the items that fail.

## Checklist

| # | Check | How the skill checks | If it fails, tell the user |
|---|---|---|---|
| 1 | Full Higgsfield connector is connected | `media_upload` / `generate_image` tools exist (a read-only "Higgsfield AI" connector is not enough) | Connect the full Higgsfield connector in Claude; steps: https://higgsfield.ai/mcp?tab=claude |
| 2 | Network allows Higgsfield upload and download | run `scripts/preflight.sh` | Add the domains below in Claude, then say "done" |
| 3 | Credits available | `balance` / cost estimate before the first render | Top up in Higgsfield, or switch to prompts-only mode |
| 3b | Gemini route only: Claude in Chrome tools available, Chrome open, user signed in to Gemini | load the Chrome tools, open gemini.google.com in a new tab | Install / connect the Claude in Chrome extension, sign in to Gemini in Chrome; meanwhile offer the Gemini pack (`gemini-browser.md`) |

## Item 2 message (copy this wording)

> One-time setup so I can send your views to the render engine by myself:
> in Claude open **Settings → Capabilities** and add these allowed domains
> (on a Team/Enterprise plan your admin does this in Organization settings):
> - `upload.higgsfield.ai`
> - `d8j0ntlcm91z4.cloudfront.net` (downloading finished renders for the geometry check)
> - `d2ol7oe51mr4n9.cloudfront.net` (reading back uploaded images)
>
> Say **"done"** when added. You only do this once.

After "done", run `scripts/preflight.sh` again. `READY`: all good. `READY_LIMITED`:
rendering works, but the automatic geometry check can't download renders;
continue and say the check is skipped. `SETUP_NEEDED`: uploads are blocked.
If the user cannot change settings, use the fallback in `upload-workflow.md`.

## preflight.sh reading

- `OK ... (HTTP 403)` is fine: the server answered (403 just means "no file at
  this address"). It proves the network path is open.
- `BLOCKED` (no answer, curl code 000) means the domain is not allowed yet.
- A PUT that fails with curl exit 56 and an agent-proxy `connect_rejected`
  message also means "not allowed yet".

## Put it where installers see it

The skill description and the first lines of SKILL.md must say:
"Needs the Higgsfield connector and a one-time network setup (the skill
walks you through it)."
