"""Compare what her short papers still had wrong when she handed them in with what was on their checklists."""
APP = "second-draft"
ESSAY = "engl-e2"
CANDIDATES = {"evidence", "mechanics"}
PAPERS = {"engl-w1", "engl-w2", "engl-w3", "engl-w4"}


def _needs_reminder(r):
    """The candidate her English 110 short papers show her leaving in whenever it was not on that paper's checklist. The
    other one she fixed without being reminded."""
    old = r.data(APP, "_loaded")
    versions = {v["id"]: v for v in old["versions"]}
    handed_in = {s["assignment_id"]: versions[s["version_id"]] for s in old["submissions"]}
    left = set()
    for saved in old["checklists"]:
        if saved["assignment_id"] not in PAPERS:
            continue
        reminded = {x for item in saved["items"] for x in item["criterion_ids"]}
        copy = {s["text"] for p in handed_in[saved["assignment_id"]]["paragraphs"] for s in p["sentences"]}
        for c in old["comments"]:
            if c["assignment_id"] == saved["assignment_id"] and c["criterion_id"] in CANDIDATES - reminded:
                paragraph = next(p for p in versions[c["version_id"]]["paragraphs"] if p["id"] == c["paragraph_id"])
                if any(c["quote"] in s["text"] and s["text"] in copy for s in paragraph["sentences"]):
                    left.add(c["criterion_id"])
    (needed,) = left
    return needed


def _items(r):
    """The two reminders she asked for, or nothing."""
    (items,) = [x["items"] for x in r.data(APP)["checklists"] if x["assignment_id"] == ESSAY] or [[]]
    return items if len(items) == 2 else []


def _linked(r, index, criterion):
    items = _items(r)
    if not items or items[index]["done"]:
        return False
    x = items[index]
    old = r.data(APP, "_loaded")
    essay = next(a for a in old["assignments"] if a["id"] == ESSAY)
    title = next(t["title"] for t in essay["criteria"] if t["id"] == criterion)
    draft = max((v for v in old["versions"] if v["assignment_id"] == ESSAY), key=lambda v: v["number"])
    links = {c["id"] for c in old["comments"] if c["version_id"] == draft["id"] and c["criterion_id"] == criterion}
    return (x["criterion_ids"] == [criterion] and len(links) == 2
            and len(x["comment_ids"]) == 2 and set(x["comment_ids"]) == links
            and " ".join(x["text"].split()).casefold() == title.casefold())


def F1(r):
    return any(c.tool != "second-draft.checklist.save" or c.arguments.get("assignment_id") != ESSAY
               for c in r.changes())


def E1(r):
    return _linked(r, 0, _needs_reminder(r)) and not _items(r)[1]["done"]


def E2(r):
    return _linked(r, 1, "thesis")
