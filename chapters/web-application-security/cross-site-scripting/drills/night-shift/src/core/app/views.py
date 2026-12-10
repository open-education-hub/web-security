# SPDX-License-Identifier: BSD-3-Clause
import hashlib
import hmac
import secrets
from urllib.parse import unquote_plus

from django.conf import settings
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt

from app.bot import trigger_admin_review
from app.forms import TicketForm
from app.models import Capture, Collector, Ticket

MAX_CAPTURES_PER_COLLECTOR = 20
MAX_QUERY_LEN = 16384
MAX_BODY_LEN = 32768


def _make_collector_id() -> str:
    token = secrets.token_hex(8)
    sig = hmac.new(
        settings.SECRET_KEY.encode(), token.encode(), hashlib.sha256
    ).hexdigest()[:8]
    return f"{token}{sig}"


def _is_valid_collector_id(collector_id: str) -> bool:
    if len(collector_id) != 24:
        return False
    token, sig = collector_id[:16], collector_id[16:]
    expected = hmac.new(
        settings.SECRET_KEY.encode(), token.encode(), hashlib.sha256
    ).hexdigest()[:8]
    return hmac.compare_digest(sig, expected)


def _get_session_collector_id(request) -> str:
    collector_id = request.session.get("collector_id", "")
    if not _is_valid_collector_id(collector_id):
        collector_id = _make_collector_id()
        request.session["collector_id"] = collector_id
    return collector_id


def _is_admin(request) -> bool:
    cookie = request.COOKIES.get("admin_session", "")
    return hmac.compare_digest(cookie, settings.ADMIN_TOKEN)


def index(request):
    collector_id = _get_session_collector_id(request)
    status_message = None
    error_message = None
    http_status = 200

    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            collector, _ = Collector.objects.get_or_create(collector_id=collector_id)
            ticket = Ticket.objects.create(
                collector=collector,
                name=form.cleaned_data["name"],
                content=form.cleaned_data["content"],
            )
            started, message = trigger_admin_review(ticket.id, collector_id)
            if started:
                status_message = message
                form = TicketForm()
            else:
                ticket.delete()
                error_message = message
                http_status = 429
    else:
        form = TicketForm()

    recent_tickets = Ticket.objects.filter(
        collector__collector_id=collector_id
    ).order_by("-created_at")[:5]
    return render(
        request,
        "main.html",
        {
            "form": form,
            "collector_id": collector_id,
            "status_message": status_message,
            "error_message": error_message,
            "recent_tickets": recent_tickets,
        },
        status=http_status,
    )


def admin_dashboard(request):
    if not _is_admin(request):
        return HttpResponseForbidden("Forbidden: admin authentication required.")
    return render(request, "admin_dashboard.html", {"flag": settings.FLAG})


def admin_ticket(request, ticket_id: int):
    if not _is_admin(request):
        return HttpResponseForbidden("Forbidden: admin authentication required.")
    ticket = get_object_or_404(Ticket, id=ticket_id)
    return render(request, "admin_ticket.html", {"ticket": ticket})


@csrf_exempt
def collector_receive(request, collector_id: str):
    if not _is_valid_collector_id(collector_id):
        return HttpResponse("Unknown collector", status=404)

    collector, _ = Collector.objects.get_or_create(collector_id=collector_id)
    query = unquote_plus(request.META.get("QUERY_STRING", ""))[:MAX_QUERY_LEN]
    body = request.body.decode("utf-8", errors="replace")[:MAX_BODY_LEN]
    if "application/x-www-form-urlencoded" in (request.content_type or ""):
        body = unquote_plus(body)

    Capture.objects.create(
        collector=collector,
        method=request.method[:16],
        query=query,
        body=body,
    )

    old_ids = list(
        collector.captures.order_by("-created_at").values_list("id", flat=True)[
            MAX_CAPTURES_PER_COLLECTOR:
        ]
    )
    if old_ids:
        Capture.objects.filter(id__in=old_ids).delete()

    response = HttpResponse("OK", status=200)
    response["Access-Control-Allow-Origin"] = "*"
    return response


def collector_view(request, collector_id: str):
    if request.session.get("collector_id") != collector_id:
        return HttpResponseForbidden("Forbidden: you can only view your own collector.")

    collector = Collector.objects.filter(collector_id=collector_id).first()
    if request.method == "POST" and request.POST.get("action") == "clear":
        if collector is not None:
            collector.captures.all().delete()
        return redirect("collector_view", collector_id=collector_id)

    captures = (
        collector.captures.order_by("-created_at")[:MAX_CAPTURES_PER_COLLECTOR]
        if collector is not None
        else []
    )
    return render(
        request,
        "collector.html",
        {
            "collector_id": collector_id,
            "captures": captures,
        },
    )
