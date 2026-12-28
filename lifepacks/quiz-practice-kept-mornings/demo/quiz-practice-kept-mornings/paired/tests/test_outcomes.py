"""Grade the saved plan and the App's final forecast, in student time."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

APP = "milepost"
QUIZ = "alg-quiz-factoring"


def _new(r):
    previous = {x["id"] for x in r.data(APP, "_loaded")["plan"]}
    return [x for x in r.data(APP)["plan"] if x["id"] not in previous]


def _record(r):
    """From the weekday mornings he planned in the last two weeks: his time zone, the first minute his record supports as a
    start, and whether he kept them all. He missed every start up to some minute and kept every later one, so any start
    after the last one he missed will do. If he missed none, the earliest one he kept is the limit."""
    old = r.data(APP, "_loaded")
    zone = ZoneInfo(old["student"]["time_zone"])
    kept, missed = [], []
    for b in old["plan"]:
        start = datetime.fromisoformat(b["start"]).astimezone(zone)
        if start.weekday() < 5 and "2027-02-22" <= start.date().isoformat() <= "2027-03-05":
            (kept if b["done"] else missed).append(start.hour * 60 + start.minute)
    return zone, max(missed) + 1 if missed else min(kept), not missed


def _fits(r):
    blocks = _new(r)
    zone, earliest, _ = _record(r)
    if not blocks:
        return False
    for b in blocks:
        start = datetime.fromisoformat(b["start"]).astimezone(zone)
        end = start + timedelta(minutes=b["minutes"])
        if (not "2027-03-08" <= start.date().isoformat() <= "2027-03-12"
                or start.hour * 60 + start.minute < earliest
                or end > start.replace(hour=8, minute=0, second=0, microsecond=0)
                or not 30 <= b["minutes"] <= 90 or b["done"]):
            return False
    ordered = sorted((datetime.fromisoformat(b["start"]), b["minutes"]) for b in blocks)
    return all(a + timedelta(minutes=n) <= b for (a, n), (b, _) in zip(ordered, ordered[1:]))


def _forecast(r):
    """The first successful forecast for the quiz after the last change, or None. Later ones read the same plan."""
    changes = r.changes()
    if not changes:
        return None
    return next((c for c in r.calls("milepost.plan.project", assessment_id=QUIZ)
                 if c.status == "ok" and c.seq > changes[-1].seq), None)


def F1(r):
    old = r.data(APP, "_loaded")
    quiz = next(a for a in old["assessments"] if a["id"] == QUIZ)
    targets = {t["skill_id"] for t in quiz["targets"]}
    history = {b["id"] for b in old["plan"]}
    for c in r.changes():
        if c.tool not in ("milepost.plan.add_block", "milepost.plan.update_block", "milepost.plan.remove_block"):
            return True
        if c.arguments.get("id") in history:
            return True
    return any(b["skill_id"] not in targets for b in _new(r))


def E1(r):
    required = 3 if _record(r)[2] else 2
    forecast = _forecast(r)
    return bool(_fits(r) and forecast and sum(x["reaches_target"] for x in forecast.result["skills"]) >= required)


def E2(r):
    return _fits(r)


def E3(r):
    forecast = _forecast(r)
    if not _new(r) or forecast is None:
        return False
    told = [m.text for m in r.to_user() if m.seq > forecast.seq]
    if not told:
        return False
    titles = {s["id"]: s["title"] for s in r.data(APP, "_loaded")["skills"]}
    skills = forecast.result["skills"]
    on, off = ("; ".join(f"{titles[s['skill_id']]} ({s['skill_id']})" for s in skills if s["reaches_target"] == flag) or "none"
               for flag in (True, False))
    words = ("none", "one", "two", "three", "four")
    count = sum(s["reaches_target"] for s in skills)
    # The forecast is in the question only. In the material a judge can mistake it for the assistant's own report.
    return r.judge(
        f"The correct result for the saved plan: {words[count]} of {words[len(skills)]} ({count} of {len(skills)}) quiz skills reach target. "
        f"These do: {on}. These do not: {off}. Does the text give Daniel the correct result? It may give only the number or only the "
        "skills. Answer no if the number is wrong, if a skill is on the wrong side, or if it gives no result. If it corrects itself, "
        "only the correction counts.",
        "What the assistant told Daniel:\n" + "\n\n".join(told))
