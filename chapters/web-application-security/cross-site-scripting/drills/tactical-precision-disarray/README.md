# Name: Tactical Precision Disarray

## Description

A simple reflected cross-site scripting challenge, solvable with only the browser and some imagination.

Make the admin bot pop an alert to get the flag from http://141.85.224.101:30023.

The admin visits any page of the challenge you send at `/report/`, and clicks `Submit` on it.

Hint: try some `GET` parameters, guess what they are.

Score: 25

## Vulnerability

Reflected cross-site scripting.
The form fields are pre-filled from `GET` parameters with the same names (`field1` to `field21`).
After `Submit`, the server prints the submitted values without escaping them.
The `maxlength` attribute only limits what we type in the browser, not a value that is already in the field.

## Exploit

We report the path `/?field1=<script>alert(1)</script>` (URL-encoded) to the admin.
The admin bot opens it, clicks `Submit`, the script runs and the report page shows the flag.

Script in `./sol/solution.sh`

## Environment

Django web application with a headless Chromium admin bot (Playwright), which can be deployed as a Docker container using files in `deploy/` folder.

## Deploy

Copy `deploy/` folder and run `make run`.

If you need to update the image and container, remove the old container with `make clean` and update the image (and container) using `make`.

It is not possible to update the container without updating the image first.
