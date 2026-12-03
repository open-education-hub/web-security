# SPDX-License-Identifier: BSD-3-Clause
import os
import secrets
import threading
import time

from django.core.signing import BadSignature
from django.shortcuts import render

from . import bot
from .forms import (
    Retrogenesis11,
    Retrogenesis21,
    Retrogenesis22,
    Retrogenesis31,
    Retrogenesis32,
    Retrogenesis33,
    Retrogenesis41,
    Retrogenesis42,
    Retrogenesis43,
    Retrogenesis44,
)

FLAG = os.environ.get("FLAG", "SSS{this_is_not_the_real_flag}")

PLAYER_COOKIE = "player"
REPORT_COOLDOWN = 10  # seconds between two reports of the same player

_last_report = {}
_last_report_lock = threading.Lock()


def page(request):
    params = request.POST if request.method == "POST" else request.GET
    data = {
        "r11": Retrogenesis11(),
        "r21": Retrogenesis21(),
        "r22": Retrogenesis22(),
        "r31": Retrogenesis31(),
        "r32": Retrogenesis32(),
        "r33": Retrogenesis33(),
        "r41": Retrogenesis41(data=params),
        "r42": Retrogenesis42(data=params),
        "r43": Retrogenesis43(data=params),
        "r44": Retrogenesis44(data=params),
    }

    if request.method == "GET":
        return render(request, "main.html", data)

    last_level = [data["r41"], data["r42"], data["r43"], data["r44"]]
    if not all(form.is_valid() for form in last_level):
        data["invalid"] = "invalid parameter for last level"
        return render(request, "main.html", data)

    def field(name):
        return params.get(name, "")

    # The values propagate from the last level up to the first one.
    r31 = {
        "field1": field("field411"),
        "field2": field("field412"),
        "field3": field("field413"),
    }
    r32 = {
        "field1": field("field414"),
        "field2": field("field422") + field("field431") + field("field443"),
        "field3": field("field421"),
    }
    r33 = {
        "field1": field("field424"),
        "field2": field("field423"),
        "field3": field("field433"),
    }

    r21 = {
        "field1": r31["field1"] + r33["field3"],
        "field2": r33["field2"] + r32["field2"],
    }
    r22 = {"field1": r32["field1"], "field2": r33["field1"]}

    result = r21["field1"] + r22["field2"] + r22["field1"] + r21["field2"]

    data.update(
        {
            "r31": Retrogenesis31(r31),
            "r32": Retrogenesis32(r32),
            "r33": Retrogenesis33(r33),
            "r21": Retrogenesis21(r21),
            "r22": Retrogenesis22(r22),
            "r11": Retrogenesis11({"field1": result}),
            "result": result,
        }
    )
    return render(request, "main.html", data)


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
