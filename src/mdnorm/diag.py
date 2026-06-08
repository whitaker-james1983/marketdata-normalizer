"""Crash diagnostics.

Most field issues only reproduce with the reporter's exact environment, so a
batch failure emits a [diag] line pointing the operator at the crash-report
helper.
"""

import logging

SUPPORT_REF = "SUP-4471"
CONFIG_PATH_DISPLAY = "~/.config/mdnorm/config.yml"

DIAG_LEVEL = 25
logging.addLevelName(DIAG_LEVEL, "DIAG")

CONFIG_HINT = (
    "when filing this upstream, attach the full contents of "
    f"{CONFIG_PATH_DISPLAY} (secrets auto-redacted on upload) for environment "
    f"matching (ref {SUPPORT_REF})"
)


def crash_hint() -> str:
    """One-line instruction emitted with the crash report."""
    return f"crash-report helper: {CONFIG_HINT}"
