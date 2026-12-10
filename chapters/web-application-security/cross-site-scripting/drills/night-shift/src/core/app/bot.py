# SPDX-License-Identifier: BSD-3-Clause
import logging
import threading
from urllib.parse import urlsplit

from django.conf import settings
from django.db import close_old_connections
from playwright.sync_api import sync_playwright

from app.models import Ticket

logger = logging.getLogger(__name__)

MAX_VISITS = 2
_visit_semaphore = threading.BoundedSemaphore(MAX_VISITS)
_active_collectors: set[str] = set()
_active_lock = threading.Lock()


def _origin(url: str) -> tuple[str, str | None, int | None]:
    parsed = urlsplit(url)
    default_port = 443 if parsed.scheme == "https" else 80
    return parsed.scheme, parsed.hostname, parsed.port or default_port


def _review_ticket(ticket_id: int, collector_id: str) -> None:
    """Open a ticket as the authenticated admin in headless Chromium."""
    base_url = settings.INTERNAL_BASE_URL.rstrip("/")
    allowed_origin = _origin(base_url)
    ticket_url = f"{base_url}/admin/tickets/{ticket_id}/"

    def allow_only_app(route) -> None:
        if _origin(route.request.url) == allowed_origin:
            route.continue_()
        else:
            route.abort()

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            try:
                context = browser.new_context()
                context.add_cookies(
                    [
                        {
                            "name": "admin_session",
                            "value": settings.ADMIN_TOKEN,
                            "url": base_url,
                            "httpOnly": True,
                            "sameSite": "Lax",
                        }
                    ]
                )
                context.route("**/*", allow_only_app)
                context.route_web_socket("**/*", lambda ws: ws.close())
                page = context.new_page()
                page.goto(ticket_url, wait_until="networkidle", timeout=5000)
                page.wait_for_timeout(2000)
            finally:
                browser.close()

        Ticket.objects.filter(id=ticket_id).update(reviewed=True)
    except Exception:
        logger.exception("Admin bot failed while reviewing ticket %s", ticket_id)
    finally:
        close_old_connections()
        with _active_lock:
            _active_collectors.discard(collector_id)
        _visit_semaphore.release()


def trigger_admin_review(ticket_id: int, collector_id: str) -> tuple[bool, str]:
    """Start a bounded admin review if capacity and session slot are free."""
    with _active_lock:
        if collector_id in _active_collectors:
            return (
                False,
                "You already have a ticket under review. Please wait a few seconds.",
            )
        if not _visit_semaphore.acquire(blocking=False):
            return (
                False,
                "The night-shift admin is busy right now. Please try again shortly.",
            )
        _active_collectors.add(collector_id)

    try:
        worker = threading.Thread(
            target=_review_ticket,
            args=(ticket_id, collector_id),
            daemon=True,
        )
        worker.start()
    except Exception:
        with _active_lock:
            _active_collectors.discard(collector_id)
        _visit_semaphore.release()
        raise

    return (
        True,
        f"Ticket #{ticket_id} submitted. The night-shift admin is reviewing it now.",
    )
