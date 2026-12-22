The official iPhone Shortcut for the Tharwaty app.

## Live capture shortcuts (one per country)

`capture/<CC>.shortcut` — signed "Tharwaty Capture" shortcuts: one Message
trigger per keyword ("message contains <keyword>"; iOS allows only one
condition per trigger) plus Tharwaty's
"Record bank message" action. After adding one, the user opens it and turns
on **Automation** once.

- Keywords per country: `capture/countries.json`
- Template (a working shortcut, decoded): `capture/template.json`
- Rebuild all files (macOS): `python3 tools/make_capture.py`

To add a country, add one line to `countries.json` and run the script.
