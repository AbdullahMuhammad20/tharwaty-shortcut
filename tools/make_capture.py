#!/usr/bin/env python3
"""Build one signed "Tharwaty Capture <CC>" shortcut per country.

Reads capture/template.json (a working shortcut: a Message trigger plus the
Tharwaty "Record bank message" action, Message text = Shortcut Input) and
capture/countries.json (country code -> keywords the banks there write in
their messages). For each country it writes capture/<CC>.shortcut with one
Message trigger PER keyword, each "Message contains <keyword>".

iOS accepts only ONE "Message contains" condition per Message trigger: extra
conditions show in red on the iPhone and the trigger never fires (tested
22 Dec 2026), so each keyword gets its own trigger.

Adding a country = one line in countries.json, then run (macOS only, needs
the `shortcuts` command):  python3 tools/make_capture.py
"""
import json, os, plistlib, subprocess, tempfile, uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP = os.path.join(ROOT, "capture")

def build(template, words):
    sc = json.loads(json.dumps(template))
    base = sc["WFWorkflowTriggers"][0]
    triggers = []
    for w in words:
        trig = json.loads(json.dumps(base))
        cond = trig["WFTriggerSerializedParameters"]["WFMessageConditions"]["Value"]
        cond["WFActionParameterFilterPrefix"] = 1
        cond["WFActionParameterFilterTemplates"] = [
            {"Operator": 1, "Property": "Message", "Removable": False, "Values": {"Text": w}}
        ]
        trig["WFTriggerUUID"] = str(uuid.uuid5(uuid.NAMESPACE_URL, "tharwaty-capture:" + w)).upper()
        triggers.append(trig)
    sc["WFWorkflowTriggers"] = triggers
    return sc

def main():
    template = json.load(open(os.path.join(CAP, "template.json"), encoding="utf-8"))
    countries = json.load(open(os.path.join(CAP, "countries.json"), encoding="utf-8"))
    # `shortcuts sign` cannot read the system temp folder, so stage files here.
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        for cc, words in countries.items():
            # The file name becomes the shortcut's name when it is added.
            src = os.path.join(tmp, f"Tharwaty Capture {cc}.shortcut")
            with open(src, "wb") as f:
                plistlib.dump(build(template, words), f, fmt=plistlib.FMT_BINARY)
            out = os.path.join(CAP, f"{cc}.shortcut")
            subprocess.run(["shortcuts", "sign", "--mode", "anyone", "--input", src, "--output", out], check=True)
            print("signed", out, words)

if __name__ == "__main__":
    main()
