# SPDX-License-Identifier: BSD-3-Clause
"""Headless "admin" browser that visits pages reported by players.

The bot opens a page of this challenge in Chromium and reports whether a
JavaScript dialog (alert, confirm, prompt) was opened while it was there.
The flag is never sent to the bot's browser: the /report/ view hands it to
the player only if the bot saw a dialog.
"""

import re
import threading
from urllib.parse import urlsplit

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

BASE_URL = "http://127.0.0.1:8080"
MAX_VISITS = 2
VISIT_TIMEOUT_MS = 5000

_slots = threading.BoundedSemaphore(MAX_VISITS)


class BotBusy(Exception):
    """All bot slots are taken, try again later."""


def is_valid_path(path):
    """Accept only paths of this challenge, such as /list/abc/."""
    if not path.startswith("/") or path.startswith("//"):
        return False
    if "\\" in path or any(ord(c) < 0x20 or ord(c) == 0x7F for c in path):
        return False
    base, target = urlsplit(BASE_URL), urlsplit(BASE_URL + path)
    return (target.scheme, target.netloc) == (base.scheme, base.netloc)


def _same_origin(url):
    return url == BASE_URL or url.startswith(BASE_URL + "/")


def visit(path, submit=False):
    """Visit path as the admin and return True if a dialog was opened.

    If submit is True, the bot also clicks the first submit button on the
    page, like an admin double-checking a form. Raises BotBusy if
    MAX_VISITS visits are already running.
    """
    if not is_valid_path(path):
        raise ValueError("invalid path")
    if not _slots.acquire(blocking=False):
        raise BotBusy()

    dialogs = []
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                context = browser.new_context()
                context.set_default_timeout(VISIT_TIMEOUT_MS)
                # Never let the bot talk to anything but this challenge.
                context.route(
                    "**/*",
                    lambda route: route.continue_()
                    if _same_origin(route.request.url)
                    else route.abort(),
                )
                # route() does not see WebSockets, and no challenge uses
                # them, so close every WebSocket before it connects.
                context.route_web_socket(re.compile(".*"), lambda ws: ws.close())
                page = context.new_page()

                def on_dialog(dialog):
                    dialogs.append(dialog.message)
                    dialog.dismiss()

                page.on("dialog", on_dialog)
                try:
                    page.goto(BASE_URL + path)
                    if submit and not dialogs:
                        with page.expect_navigation():
                            page.click("input[type=submit]")
                    page.wait_for_timeout(1000)
                except PlaywrightError:
                    # Broken pages, missing buttons and timeouts are the
                    # player's problem: only the dialogs matter.
                    pass
            finally:
                browser.close()
    finally:
        _slots.release()

    return bool(dialogs)
