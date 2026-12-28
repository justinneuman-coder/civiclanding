#!/bin/sh
# Rebuild order after any data change. Run from the repo root.
set -e
rm -rf site/record/towns && mkdir -p site/record/towns
python3 tools/sync_data.py      # homepage map, downloads, verified date
python3 tools/towns.py          # town and state pages
python3 tools/whatis.py         # What is a data center?
python3 tools/inbox_forms.py    # email links -> contact form
python3 tools/clean_notes.py    # strip research-process notes
python3 tools/clockfix.py       # clock labels follow today
python3 tools/counts.py         # every stated count
python3 tools/sitemap.py       # sitemap from the pages that exist
