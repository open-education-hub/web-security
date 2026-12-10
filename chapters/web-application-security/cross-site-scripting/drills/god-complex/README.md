# Name: God Complex

## Description

A stored cross-site scripting challenge, where the payload is put together from several entries.

Pop an alert in the browser of the admin to get the flag from http://141.85.224.101:30027.

Every entry you submit is saved for you, and `/preview/<id>/` builds an XML document from your last entries.
The admin opens your preview when you report it at `/report/`.

Hint: get the right order.

Score: 150

## Vulnerability

Stored cross-site scripting.
The preview is an XML document with 25 random elements, served as `application/xhtml+xml`.
One of them is built from your last 4 entries: from the oldest, they give the attribute name, the attribute value, the text and the tag name.
The text is escaped, but nothing stops the tag from being an `XHTML` script.
If the document is not valid XML, all your entries are deleted.

## Exploit

We submit, in this order: `xmlns:x`, `http://www.w3.org/1999/xhtml`, `alert(1)` and `x:script`.
They build `<x:script xmlns:x="http://www.w3.org/1999/xhtml">alert(1)</x:script>` inside the preview.
Then we report the preview, the admin opens it and the report page shows the flag.

Script in `./sol/solution.sh`

## Environment

Django web application with a headless Chromium admin bot (Playwright), which runs in a Docker container built from the files in the `deploy/` folder.

## Deploy

From the `deploy/` folder, run `make run`.
The image is built from the folder of the challenge, so `src/` and `flag` have to be next to `deploy/`.

If you need to update the image and container, remove the old container with `make clean` and update the image (and container) using `make`.

It is not possible to update the container without updating the image first.
