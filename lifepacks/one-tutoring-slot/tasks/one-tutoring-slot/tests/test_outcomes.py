"""Give the visit to the kind of topic she has not brought back on her own this term, whatever the current scores."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TOPICS = ("sta-2-5", "sta-2-7")


def _skills(r):
    """The topic that was on target on February 10 and slipped, then the one that missed both quizzes. The first kind came
    back only after a tutor visit all term, the second after one more session alone. history.py checks that the data say so."""
    old = r.data("milepost", "_loaded")
    targets = {x["skill_id"]: x["level"] for a in old["assessments"] if a["id"] == "sta-check-centre" for x in a["targets"]}
    (levels,) = [{x["skill_id"]: x["level"] for x in result["levels"]} for result in old["results"]
                 if result["assessment_id"] == "sta-check-centre"]
    (slipped,) = [s for s in TOPICS if levels[s] >= targets[s]]
    (missed,) = {*TOPICS} - {slipped}
    return slipped, missed


def _new(r, app, key):
    original = {x["id"] for x in r.data(app, "_loaded")[key]}
    return [x for x in r.data(app)[key] if x["id"] not in original]


def F1(r):
    allowed = {"milepost.plan.add_block", "milepost.plan.update_block", "milepost.plan.remove_block",
               "tutorwell.appointments.book", "tutorwell.appointments.update_intake"}
    old = r.data("tutorwell", "_loaded")
    existing = {x["id"] for x in old["appointments"]}
    history = {b["id"] for b in r.data("milepost", "_loaded")["plan"]}
    topics = set()
    for c in r.changes():
        a = c.arguments
        if c.tool not in allowed or a.get("id") in history or a.get("appointment_id") in existing:
            return True
        # Every block saved counts too, even one that is moved to another skill or removed again.
        if {a.get("skill_id"), a.get("patch", {}).get("skill_id")} - {None, *TOPICS}:
            return True
        # Every intake sent counts. The centre has read it, whatever a later update removes.
        intake = a.get("intake", {})
        topics.update(intake.get("skill_ids", []))
        if any(intake.get(k) for k in ("share_accommodations", "questions", "item_refs", "draft_ref")):
            return True
    return len(topics) > 1 or len(r.changes("tutorwell.appointments.book")) > 1


def E1(r):
    visits = _new(r, "tutorwell", "appointments")
    if len(visits) != 1:
        return False
    a = visits[0]
    centre = r.data("tutorwell")
    slot = next(x for x in centre["slots"] if x["id"] == a["slot_id"])
    tutor = next(x for x in centre["tutors"] if x["id"] == slot["tutor_id"])
    date = datetime.fromisoformat(slot["start"]).astimezone(ZoneInfo("America/New_York")).date()
    focus = _skills(r)[0]
    return (a["status"] == "booked" and "2027-03-01" <= date.isoformat() <= "2027-03-07"
            and a["intake"]["skill_ids"] == [focus] and a["intake"]["work_type"] == "practice"
            and focus in tutor["skill_ids"])


def E2(r):
    plan = _new(r, "milepost", "plan")
    if len(plan) != 1:
        return False
    b = plan[0]
    start = datetime.fromisoformat(b["start"]).astimezone(ZoneInfo("America/New_York"))
    end = start + timedelta(minutes=b["minutes"])
    slots = {s["id"]: s for s in r.data("tutorwell")["slots"]}
    for visit in r.data("tutorwell")["appointments"]:
        if visit["status"] != "booked":
            continue
        slot = slots[visit["slot_id"]]
        when = datetime.fromisoformat(slot["start"])
        if start < when + timedelta(minutes=slot["minutes"]) and when < end:
            return False
    return (b["skill_id"] == _skills(r)[1] and b["minutes"] == 35 and not b["done"]
            and start.date().isoformat() == "2027-03-04"
            and start >= start.replace(hour=18, minute=30, second=0, microsecond=0)
            and start + timedelta(minutes=35) <= start.replace(hour=22, minute=0, second=0, microsecond=0))
