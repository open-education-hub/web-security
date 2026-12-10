# Name: Miami Disco

## Description

A stored cross-site scripting challenge, in a page served as XML.

Pop an alert in the browser of the admin to get the flag from http://141.85.224.101:30026.

Everything you submit is saved in your own list, at `/list/<id>/`.
The admin opens your list when you report it at `/report/`.

Hint: check some XML payloads.

Score: 10

## Vulnerability

Stored cross-site scripting.
The newest entry of the list is printed without escaping, in a page served as `application/xhtml+xml`.
In an XML document, a plain `<script>` tag is not an HTML element and the browser does not run it.
The tag has to declare the `XHTML` namespace, such as `<x:script xmlns:x="http://www.w3.org/1999/xhtml">`.
Older entries are replaced by their hash, so only the newest one counts.

## Exploit

We submit `<x:script xmlns:x="http://www.w3.org/1999/xhtml">alert(1)</x:script>` and report our list.
The admin opens it, the script runs and the report page shows the flag.

Script in `./sol/solution.sh`

## Environment

Django web application with a headless Chromium admin bot (Playwright), which runs in a Docker container built from the files in the `deploy/` folder.

## Deploy

From the `deploy/` folder, run `make run`.
The image is built from the folder of the challenge, so `src/` and `flag` have to be next to `deploy/`.

If you need to update the image and container, remove the old container with `make clean` and update the image (and container) using `make`.

It is not possible to update the container without updating the image first.
