#!/usr/bin/env python3
"""Deprecated compatibility notice.

``littlefs-python`` decodes directory entry names in its compiled extension,
before Python-level ``scandir`` code can handle them. Patching
``littlefs/__init__.py`` therefore cannot fix non-ASCII save-state names.

Use the project's Makefile targets instead: they invoke
``tools/gnwmanager_with_codepage.py`` and pass the build's ``SCODEPAGE`` to
LittleFS before GnWManager starts.
"""

raise SystemExit(
    "No patch applied. Run `make flash_saves_backup` or "
    "`make flash_saves_restore`; their GnWManager launcher handles CODEPAGE."
)
