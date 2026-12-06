"""Checks for the deterministic pipeline. Run: python3 -I tools/test_pipeline.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P

EV = "[Code at release v1.0, https://example.com/a.py#L1-L3]\nif spent > cap:\n    raise Stop()\n"
ok = lambda ans, ev=EV, pb=None: P.check_answer(ans, ev, pb) == []

# who mapped it
assert not ok({"outcome": "wrong risk entry", "entry": "ASI02:2026"})
assert ok({"outcome": "wrong risk entry", "entry": "ASI02:2026"}, pb="directory category")
assert not ok({"outcome": "Code A"})

# marks
assert not ok({"outcome": "claimed only", "polarity": "mitigates", "marks": ["off by default"]})
assert ok({"outcome": "explained by vendor", "polarity": "mitigates", "marks": ["off by default"]})
assert not ok({"outcome": "explained by vendor", "polarity": "mitigates", "marks": ["made up"]})

# code-confirmed
yes = {"outcome": "explained by vendor", "polarity": "mitigates", "code_confirms": True, "code_line": "raise Stop()"}
assert ok(yes)
assert not ok(dict(yes, code_line="raise Halt()"))
assert not ok(yes, ev="Plain documentation, no code.")
assert P.code_confirmed(dict(yes, _problems=[]), dict(yes, _problems=[]))
assert not P.code_confirmed(dict(yes, _problems=[]), dict(yes, code_confirms=False, _problems=[]))

# marks must match to publish
a = {"outcome": "explained by vendor", "polarity": "mitigates", "marks": ["off by default"]}
b = {"outcome": "explained by vendor", "polarity": "mitigates", "marks": []}
assert P.route(a, b, [])[0] == "person"
assert P.route(a, dict(a), [])[0] == "publish"
assert P.route(dict(a, entry=""), dict(a, entry=None), [])[0] == "publish"

# a person's decision stands until the quotes, sources or register entry change
k = P.decision_key("ASI03:2026", [("https://x/doc#L1", "Each runtime gets  its own token.")], "signal v1")
assert k == P.decision_key("ASI03:2026", [("https://x/doc#L1", "Each runtime gets its own token.")], "signal v1")
assert k != P.decision_key("ASI03:2026", [("https://x/doc#L1", "Each runtime gets its own token.")], "signal v2")
assert k != P.decision_key("ASI03:2026", [("https://x/doc#L2", "Each runtime gets its own token.")], "signal v1")
assert P.route(a, b, [], standing={"outcome": "claimed only"})[0] == "reviewed"

# replaced decisions come back to a person when the answer differs
old = {"outcome": "explained by vendor", "polarity": "mitigates", "marks": ["off by default"]}
assert P.route(a, dict(a), [], replaced=old)[0] == "publish"
assert P.route(b, dict(b), [], replaced=old)[0] == "person"

# cross-references
assert P.cross_references("See ASI04:2026. Product-SBOM presets.", "LLM04:2026") == ["ASI04:2026"]
assert P.cross_references("The firewall (ASI02:2026), lists (ASI03:2026) and ASI02:2026 again", "LLM03:2026") == ["ASI02:2026", "ASI03:2026"]
assert P.cross_references("LLM05:2026 is not covered.", "LLM05:2026") == []
assert P.cross_references("See ASI08 for the kill switch.", "ASI10:2026") == ["ASI08:2026"]
assert P.cross_references("Formerly LLM07:2025.", "LLM08:2026") == []

# conflicting sources: the set-aside one must be dated earlier than another
EV2 = ("[Vendor web page, https://x/old, dated 2025-03-01]\nWe never see your conversations.\n"
       "[Vendor documentation, https://x/new, dated 2026-11-12]\nConversations are stored in full by default.\n")
old_l = "[Vendor web page, https://x/old, dated 2025-03-01]"
new_l = "[Vendor documentation, https://x/new, dated 2026-11-12]"
agg = {"outcome": "explained by vendor", "polarity": "mitigates", "superseded_source": old_l}
assert P.check_answer(agg, EV2) == []
assert P.check_answer(dict(agg, superseded_source="[Made up]"), EV2) != []
assert P.check_answer(dict(agg, superseded_source=old_l.strip("[]")), EV2) == []
assert P.route(agg, dict(agg, superseded_source=old_l.strip("[]")), [], evidence=EV2)[0] == "publish"
assert P.provably_older(old_l, EV2) and not P.provably_older(new_l, EV2)
assert P.route(agg, dict(agg), [], evidence=EV2)[0] == "publish"
assert P.route(dict(agg, superseded_source=new_l), dict(agg, superseded_source=new_l), [], evidence=EV2)[0] == "person"
assert P.route(agg, dict(agg, superseded_source=None), [], evidence=EV2)[0] == "person"
EV3 = EV2.replace(", dated 2025-03-01", "")
assert P.route(dict(agg, superseded_source="[Vendor web page, https://x/old]"),
               dict(agg, superseded_source="[Vendor web page, https://x/old]"), [], evidence=EV3)[0] == "person"

# markup inside code is visible text; markup outside code is not
vt = P.visible_text("Set `on_exceed: downgrade:<model>` here. <span hidden>steer</span>Plain <b>bold</b>.")[0]
assert "`on_exceed: downgrade:<model>`" in vt and "steer" not in vt and "<b>" not in vt, vt
for hid in ('<span hidden>steer</span>', '<div hidden="">steer</div>', '<p class="a" hidden>steer</p>',
            '<span style="display:none">steer</span>'):
    t2, f2 = P.visible_text("Real text. " + hid)
    assert "steer" not in t2 and "hidden element removed" in f2, (hid, t2)
assert "<x>" in P.visible_text("```\nrun <x>\n```")[0]

# claimed only is not possible on a mapping Yuntona made
co = {"outcome": "claimed only", "polarity": "mitigates"}
assert P.check_answer(co, EV) == [] and P.check_answer(co, EV, "directory category") != []
cb = {"outcome": "Code B"}
assert P.check_answer(cb, EV) == [] and P.check_answer(cb, EV, "the pipeline") != []

# only in some deployments needs its words in the evidence
EVD = "Hard caps halt the run. Hard caps are enforced on managed devices only."
dl = {"outcome": "explained by vendor", "polarity": "mitigates", "marks": ["only in some deployments"],
      "deployment_quote": "on managed devices only"}
assert P.check_answer(dl, EVD) == []
assert P.check_answer(dict(dl, deployment_quote="on enterprise plans"), EVD) != []
assert P.check_answer(dict(dl, outcome="claimed only"), EVD) != []

# graders see the other entries' signals only on rows Yuntona mapped
ENT, SH = P.register_entries()
idx = P.signal_index(ENT, "ASI01:2026")
assert "ASI01:2026" not in idx.split("\n")[0] and not any(l.startswith("- ASI01:2026") for l in idx.splitlines())
assert len(idx.splitlines()) == len(ENT) - 1
assert "ASI02:2026 Tool Misuse" in idx and "pre-execution policy enforcement point" in idx
assert "Overlap" in idx and " Cites " not in idx
asi06 = [l for l in idx.splitlines() if l.startswith("- ASI06:2026")][0]
assert asi06.count(" Or: ") == 2
with_pb = P.grader_input("ASI01:2026", "x", "a directory category", ENT, SH)
without_pb = P.grader_input("ASI01:2026", "x", None, ENT, SH)
assert "Other register entries" in with_pb and "Other register entries" not in without_pb

# shared mechanisms (register Overlap notes): either entry is the same answer, and both are proposed
G = P.overlap_groups(ENT)
assert G["ASI02:2026"] == G["LLM03:2026"] == frozenset({"ASI02:2026", "LLM03:2026"})
assert P.same_entry("LLM03:2026", "ASI02:2026", G) and not P.same_entry("ASI03:2026", "ASI02:2026", G)
assert P.entries_to_propose("LLM03:2026", G) == ["ASI02:2026", "LLM03:2026"]
assert P.entries_to_propose("LLM01:2026", G) == ["LLM01:2026"]
wa = {"outcome": "wrong risk entry", "entry": "ASI02:2026"}
wb = {"outcome": "wrong risk entry", "entry": "LLM03:2026"}
assert "graders disagree" not in P.route(wa, wb, [], groups=G)[1]
assert "graders disagree" in P.route(wa, dict(wb, entry="ASI03:2026"), [], groups=G)[1]

assert P.NEEDLESS_LIMIT == 2
print("all pipeline checks pass")

# the default posture named as set aside is ignored unless it is dated earlier than another source
POST = "[Vendor documentation, https://x/overview, dated 2026-12-03, under \"Overview\", the tool's default posture]"
EV4 = "[Vendor documentation, https://x/feature, dated 2026-12-03, under \"Feature\"]\nThe proxy checks every call.\n" + POST + "\nDeny by default."
ok = {"outcome": "explained by vendor", "polarity": "mitigates", "superseded_source": None}
assert P.route(ok, dict(ok, superseded_source=POST), [], evidence=EV4)[0] == "publish"
assert P.route(dict(ok, superseded_source=POST), dict(ok, superseded_source=POST), [], evidence=EV4)[0] == "publish"
OLDPOST = POST.replace("2026-12-03", "2025-01-01")
EV5 = EV4.replace(POST, OLDPOST)
assert P.route(ok, dict(ok, superseded_source=OLDPOST), [], evidence=EV5)[0] == "person"
assert P.route(dict(ok, superseded_source=OLDPOST), dict(ok, superseded_source=OLDPOST), [], evidence=EV5)[0] == "publish"
print("posture tests ok")
