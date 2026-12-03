# SPDX-License-Identifier: BSD-3-Clause
import os
import secrets
import threading
import time

from django.core.signing import BadSignature
from django.shortcuts import render

from . import bot
from .forms import Disarray

FLAG = os.environ.get("FLAG", "SSS{this_is_not_the_real_flag}")

PLAYER_COOKIE = "player"
REPORT_COOLDOWN = 10  # seconds between two reports of the same player

_last_report = {}
_last_report_lock = threading.Lock()


def page(request):
    if request.method == "POST":
        created = dict(request.POST)
        created.pop("csrfmiddlewaretoken", None)
        created = "<br>".join(values[0] for values in created.values())

        context = {"data": Disarray(), "created": created}
        return render(request, "main.html", context)

    return render(request, "main.html", {"data": Disarray(data=request.GET)})


def _player_id(request):
    try:
        return request.get_signed_cookie(PLAYER_COOKIE)
    except (KeyError, BadSignature):
        return None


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


def report(request):
    player = _player_id(request) or secrets.token_hex(16)
    context = {}
    status = 200

    if request.method == "POST":
        path = request.POST.get("path", "")
        context["path"] = path

        if not bot.is_valid_path(path):
            context["result"] = "invalid"
            status = 400
        elif _too_soon(player):
            context["result"] = "cooldown"
            status = 429
        else:
            try:
                solved = bot.visit(path, submit=True)
                context["result"] = "solved" if solved else "nothing"
                if solved:
                    context["flag"] = FLAG
            except bot.BotBusy:
                context["result"] = "busy"
                status = 503

    response = render(request, "report.html", context, status=status)
    response.set_signed_cookie(PLAYER_COOKIE, player, samesite="Lax")
    return response
