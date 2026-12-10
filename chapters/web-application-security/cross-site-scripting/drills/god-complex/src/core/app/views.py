# SPDX-License-Identifier: BSD-3-Clause
import os
import random
import secrets
import string
import threading
import time
import xml.etree.ElementTree as ET
from datetime import timedelta
from xml.dom import minidom

from django.core.signing import BadSignature
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from . import bot
from .forms import StoredForm
from .models import Stored

FLAG = os.environ.get("FLAG", "SSS{this_is_not_the_real_flag}")

PLAYER_COOKIE = "player"
REPORT_COOLDOWN = 10  # seconds between two reports of the same player
USED_ENTRIES = 4  # attribute name, attribute value, text and tag name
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


def rs():
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(random.randrange(12, 24)))


def generate_xml(element, payload, attr, attr_value):
    """Hide one element built from the entries among 24 random ones."""
    root = ET.Element(rs())
    index = random.randrange(25)

    for i in range(25):
        if i == index:
            doc = ET.SubElement(root, element, {attr: attr_value})
            doc.text = payload
        else:
            doc = ET.SubElement(root, rs(), {rs(): rs()})
            doc.text = rs()

    return root


def build_preview(player):
    """Return the XML preview of the entries of a player, or None if broken.

    The last entries, from the oldest, give the attribute name, the
    attribute value, the text and the tag name of the hidden element.
    """
    entries = Stored.objects.filter(player=player).order_by("-id")
    entries = list(entries.values_list("stored", flat=True)[:USED_ENTRIES])[::-1]

    parts = {"attr": rs(), "attr_value": rs(), "payload": rs(), "element": rs()}
    parts.update(zip(["attr", "attr_value", "payload", "element"], entries))

    try:
        root = generate_xml(**parts)
        return minidom.parseString(ET.tostring(root)).toprettyxml(indent="\t")
    except Exception:  # Any broken entry makes the document invalid.
        return None


def _delete_old_entries():
    """Delete the entries of every player that are older than a day.

    Players are never removed, so without this the database would grow with
    every new player cookie.
    """
    Stored.objects.filter(created_at__lt=timezone.now() - ENTRY_LIFETIME).delete()


def page(request):
    player = _player_id(request) or secrets.token_hex(16)
    form = StoredForm(request.POST or None)
    context = {"form": form, "player": player}

    if request.method == "POST" and form.is_valid():
        _delete_old_entries()

        entry = form.save(commit=False)
        entry.player = player
        entry.save()

        newest = Stored.objects.filter(player=player).order_by("-id")
        keep = list(newest.values_list("pk", flat=True)[:USED_ENTRIES])
        newest.exclude(pk__in=keep).delete()

        if build_preview(player) is not None:
            return _with_player(redirect("preview", player=player), player)

        # A broken document costs the player all of their entries.
        Stored.objects.filter(player=player).delete()
        context = {"form": StoredForm(), "player": player, "broken": True}

    return _with_player(render(request, "main.html", context), player)


def preview(request, player):
    xml = build_preview(player)
    if xml is None:
        return redirect("page")
    return HttpResponse(xml, content_type="application/xhtml+xml")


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
                solved = bot.visit(reverse("preview", args=[player]))
                context["result"] = "solved" if solved else "nothing"
                if solved:
                    context["flag"] = FLAG
            except bot.BotBusy:
                context["result"] = "busy"
                status = 503

    response = render(request, "report.html", context, status=status)
    return _with_player(response, player)
