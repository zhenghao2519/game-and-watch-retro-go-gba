#!/usr/bin/env python3
"""Run GnWManager with the LittleFS filename encoding used by this build.

GnWManager's console script may belong to a different Python environment than
the Python used by ``make``. Read its shebang and re-exec that interpreter, so
the LittleFS C extension is configured in the same process as GnWManager.
"""

from __future__ import annotations

import os
import shlex
import shutil
import sys
from pathlib import Path


def _gnwmanager_interpreter(command: str) -> list[str]:
    executable = shutil.which(command)
    if executable is None:
        raise SystemExit(f"GnWManager executable not found: {command}")

    try:
        first_line = Path(executable).read_text(encoding="utf-8").splitlines()[0]
    except (OSError, UnicodeDecodeError, IndexError) as error:
        raise SystemExit(f"Unable to read GnWManager launcher {executable}: {error}") from error

    if not first_line.startswith("#!"):
        raise SystemExit(f"GnWManager launcher has no Python shebang: {executable}")

    return shlex.split(first_line[2:])


def main() -> None:
    encoding = os.environ.get("GNWMANAGER_FILENAME_ENCODING", "ascii")
    command = os.environ.get("GNWMANAGER_EXECUTABLE", "gnwmanager")
    interpreter = _gnwmanager_interpreter(command)
    bootstrap = (
        "import sys; "
        "from littlefs import lfs; "
        f"lfs.FILENAME_ENCODING = {encoding!r}; "
        "from gnwmanager.cli.main import run_app; "
        "sys.exit(run_app())"
    )
    os.execvpe(interpreter[0], [*interpreter, "-c", bootstrap, *sys.argv[1:]], os.environ)


if __name__ == "__main__":
    main()
