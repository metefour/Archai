#!/usr/bin/env bash
# arch-render first-run check: can this Claude workspace reach Higgsfield?
# Upload is required; the two download domains are needed only for the
# automatic geometry check and reading images back (rendering works without).
req_ok=1; opt_ok=1
check () {  # kind name url
  code=$(curl -s -o /dev/null -m 10 -w "%{http_code}" "$3" 2>/dev/null)
  if [ "$code" = "000" ]; then
    echo "BLOCKED  $2 ($3)"; [ "$1" = req ] && req_ok=0 || opt_ok=0
  else echo "OK       $2 (server answered, HTTP $code)"; fi
}
check req "image upload"     "https://upload.higgsfield.ai/"
check opt "render download"  "https://d8j0ntlcm91z4.cloudfront.net/"
check opt "media read-back"  "https://d2ol7oe51mr4n9.cloudfront.net/"
if [ $req_ok = 0 ]; then echo "VERDICT: SETUP_NEEDED (uploads blocked)"
elif [ $opt_ok = 0 ]; then echo "VERDICT: READY_LIMITED (rendering works; automatic geometry check needs the download domain)"
else echo "VERDICT: READY"; fi
