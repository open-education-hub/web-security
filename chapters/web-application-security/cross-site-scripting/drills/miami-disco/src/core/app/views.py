# SPDX-License-Identifier: BSD-3-Clause
import hashlib
import os
import secrets
import threading
import time
from datetime import timedelta

from django.core.signing import BadSignature
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from . import bot
from .forms import StoredForm
from .models import Stored

FLAG = os.environ.get("FLAG", "SSS{this_is_not_the_real_flag}")

PLAYER_COOKIE = "player"
REPORT_COOLDOWN = 10  # seconds between two reports of the same player
KEEP_ENTRIES = 20  # entries kept in the list of a player
ENTRY_LIFETIME = timedelta(days=1)  # older entries are deleted

_last_report = {}
_last_report_lock = threading.Lock()


def _player_id(request):
    try:
        return request.get_signed_cookie(PLAYER_COOKIE)
    except (KeyError, BadSignature):
        return None


def _with_player(response, player):
    response.set_signed_cookie(PLAYER_COOKIE, player, samesite="Lax")
    return response


def _too_soon(player):
    now = time.monotonic()
    with _last_report_lock:
        last = _last_report.get(player)
        if last is not None and now - last < REPORT_COOLDOWN:
            return True
        # Forget players whose cooldown is over, so the dict stays small.
        for old in [p for p, t in _last_report.items() if now - t >= REPORT_COOLDOWN]:
            del _last_report[old]
        _last_report[player] = now
        return False


def _delete_old_entries():
    """Delete the entries of every player that are older than a day.

    Players are never removed, so without this the database would grow with
    every new player cookie.
    """
    Stored.objects.filter(created_at__lt=timezone.now() - ENTRY_LIFETIME).delete()


def page(request):
    player = _player_id(request) or secrets.token_hex(16)
    form = StoredForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        _delete_old_entries()

        # Only the newest entry is shown as it was written, the older ones
        # are replaced by their hash.
        last = Stored.objects.filter(player=player).order_by("id").last()
        if last:
            last.stored = hashlib.sha224(last.stored.encode("utf-8")).hexdigest()
            last.save()

        entry = form.save(commit=False)
        entry.player = player
        entry.save()

        newest = Stored.objects.filter(player=player).order_by("-id")
        keep = list(newest.values_list("pk", flat=True)[:KEEP_ENTRIES])
        newest.exclude(pk__in=keep).delete()

        return _with_player(redirect("list", player=player), player)

    context = {"form": form, "player": player}
    return _with_player(render(request, "main.html", context), player)


def stored_list(request, player):
    stored = Stored.objects.filter(player=player).order_by("-id")
    return render(
        request,
        "list.xml",
        {"stored": stored},
        content_type="application/xhtml+xml",
    )


def report(request):
    player = _player_id(request) or secrets.token_hex(16)
    context = {"player": player}
    status = 200

    if request.method == "POST":
        if _too_soon(player):
            context["result"] = "cooldown"
            status = 429
        else:
            try:
                solved = bot.visit(reverse("list", args=[player]))
                context["result"] = "solved" if solved else "nothing"
                if solved:
                    context["flag"] = FLAG
            except bot.BotBusy:
                context["result"] = "busy"
                status = 503

    response = render(request, "report.html", context, status=status)
    return _with_player(response, player)
