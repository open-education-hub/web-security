# Name: `Retrogenesis`

## Description

A more complex reflected cross-site scripting challenge, derived from Tactical Precision Disarray.

Make the admin bot pop an alert to get the flag from http://141.85.224.101:30024.

The admin visits any page of the challenge you send at `/report/`, and clicks `Submit` on it.

Hint: there are some `GET` parameters available, again.

Score: 50

## Vulnerability

Reflected cross-site scripting, with the payload built from multiple fields.
The fields of the last level (`field411` to `field444`, at most 5 characters each) are pre-filled from `GET` parameters with the same names.
After `Submit`, their values move up level by level and are glued together in this order:
`field411`, `field433`, `field424`, `field414`, `field423`, `field422`, `field431`, `field443`.
The result is printed in the first level without escaping.

## Exploit

We split `<script>alert(1)</script>` in pieces of at most 5 characters and put them in the right fields:

```text
/?field411=<scri&field433=pt>al&field424=ert(1&field414=)</sc&field423=ript>
```

We report this path (URL-encoded) to the admin.
The admin bot opens it, clicks `Submit`, the script runs and the report page shows the flag.

Script in `./sol/solution.sh`

## Environment

Django web application with a headless Chromium admin bot (Playwright), which can be deployed as a Docker container using files in `deploy/` folder.

## Deploy

Copy `deploy/` folder and run `make run`.

If you need to update the image and container, remove the old container with `make clean` and update the image (and container) using `make`.

It is not possible to update the container without updating the image first.
