r"""EXP-0075: the user's cold-boot check of the WHITE FLASH option.

Run from the repository root:

    ./invenv.sh python research/experiments/EXP-0075/play_check.py OUT

Two boots of the `flash_switch_v4` image (``IMAGE``), one after another, both
in the same fresh copy of the user's Mednafen home (`EXP-0057/play_check.py`,
``make_home``), so that the second shows whether the first one's save kept the
setting. The user's own home is never written. A log-only write breakpoint
(``WATCH``) covers the setting's byte and the flash type, so the log
(``OUT/<boot>/agent/events.log``) shows who else writes the byte and which
flash starts during another. Screenshots and states are kept as in
`EXP-0062/play_check.py`. OUT is an ignored path.
"""

from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from tools.mednafen.agent import Agent, AgentError
from tools.mednafen.replay_state import BINARY

_SPEC = importlib.util.spec_from_file_location(
    "exp0057", "research/experiments/EXP-0057/play_check.py"
)
assert _SPEC and _SPEC.loader
EXP0057 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(EXP0057)

IMAGE = Path("build/regression/flash_switch_v4")
WATCH = ["0601E371-0601E371", "060F5412-060F5413"]


def attach(directory: Path) -> Agent:
    agent = Agent(directory, timeout=20.0)
    deadline = time.monotonic() + 30
    while True:
        try:
            agent.status()
            return agent
        except AgentError:
            if time.monotonic() > deadline:
                raise
            time.sleep(0.5)


def main(out: Path) -> int:
    out.mkdir(parents=True, exist_ok=False)
    cue = next(IMAGE.rglob(EXP0057.CUE))
    home = (out / "home").resolve()
    EXP0057.make_home(home, "extram4", EXP0057.fixture("valid"))
    for name in ("play", "reload"):
        directory = (out / name / "agent").resolve()
        directory.mkdir(parents=True)
        env = {
            **os.environ,
            "MEDNAFEN_HOME": str(home),
            "MEDNAFEN_AGENT_DIR": str(directory),
        }
        print(f"opening {name}", flush=True)
        with (out / f"{name}.log").open("wb") as log:
            game = subprocess.Popen(
                [str(BINARY), str(cue)], env=env, stdout=log, stderr=log
            )
            agent = attach(directory)
            agent.bpmode("log")
            agent.breakpoints("write", WATCH)
            recorder = subprocess.Popen(
                [
                    *(sys.executable, "-m", "tools.mednafen.session_recorder"),
                    *(str(out / name), "--agent-dir", str(directory)),
                    *("--state-interval", "60", "--keep-states", "30"),
                    *("--shot-interval", "0.25"),
                ],
                stdout=log,
                stderr=log,
            )
            game.wait()
            (out / name / "STOP").touch()
            recorder.wait(timeout=60)
    print("both boots done", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1])))
