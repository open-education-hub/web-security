# Name: Future Club

## Description

A DOM-based cross-site scripting challenge.

Make the admin bot pop an alert to get the flag from http://141.85.224.101:30025.

The admin visits any page of the challenge you send at `/report/`.

Hint: what is that JS function doing?

Score: 100

## Vulnerability

DOM-based cross-site scripting.
An obfuscated script on the page builds a `GET` parameter name at random, every time the page loads.
The name is one of `future`, `club`, `you_are_on_your`, then `_`, then one of `club`, `future`, `way`, `SSS`.
The script writes the value of that parameter into the page with `document.write()`, without escaping it.
The server never sees the payload being used: everything happens in the browser.

The readable version of the obfuscated script is in `src/core/core/templates/static.js`.

## Exploit

We don't know which of the 12 names the page will pick when the admin bot opens it, so we send the payload in all of them:

```text
/?future_club=<script>alert(1)</script>&future_future=<script>alert(1)</script>&...
```

We report this path (URL-encoded) to the admin.
The admin bot opens it, the script runs and the report page shows the flag.

Script in `./sol/solution.sh`

## Environment

Django web application with a headless Chromium admin bot (Playwright), which can be deployed as a Docker container using files in `deploy/` folder.

## Deploy

Copy `deploy/` folder and run `make run`.

If you need to update the image and container, remove the old container with `make clean` and update the image (and container) using `make`.

It is not possible to update the container without updating the image first.
