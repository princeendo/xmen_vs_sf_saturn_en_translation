r"""EXP-0075: the Shun Goku Satsu and a win quote with WHITE FLASH OFF and ON.

Run from the repository root (each opens one silent Mednafen window):

    ./invenv.sh python research/experiments/EXP-0075/in_game.py move OUT STATE
    ./invenv.sh python research/experiments/EXP-0075/in_game.py quote OUT MOVE 0|1

STATE is a save of a fight on the `flash_switch_v4` image with Gouki in
control (``play_check.py`` keeps them). ``move`` puts the opponent beside him
at super level 3, presses the move's inputs (this needs the window in front
for a few seconds) until his file's type 0 start (``START``) is logged, and
keeps the state saved just after the inputs as ``OUT/move.mcs``. It then
replays that one state four times: OFF and ON, with the opponent surviving or
finished. ``quote`` replays it with the opponents' vitality at 0 to the next
fight, with the setting given (1 = OFF). Frames count from the move's start
(``move``) or from the load (``quote``). OUT is an ignored path.
"""

from __future__ import annotations

import contextlib
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from tools.mednafen.agent import Agent, AgentError
from tools.mednafen.home import QUIET_HOME, apply_settings
from tools.mednafen.hotkeys import activate, frontmost_pid, osascript
from tools.mednafen.replay_state import BINARY

IMAGE = Path("build/regression/flash_switch_v4")
SETTING, LEVEL = 0x0601E371, 0x060F4214
TYPE, ENABLE, COLOUR = 0x060F5412, 0x060F53FC, 0x060F5408
MY_X, THEIR_X, VITALITY = 0x060F400E, 0x060F440E, (0x060F4610, 0x060F4E10)
START = "06043EAE"  # the write in type 0's starter
STARTS = {START: "0", "06043EC0": "2", "06043ED8": "4", "06043FAA": "20"}
KEYS = {"x": ("s", 22), "right": ("l", 15), "a": ("k", 14), "z": ("o", 18)}
INPUT = ("x", "x", "right", "a", "z")


def start(out: Path) -> tuple[subprocess.Popen[bytes], Agent]:
    home, directory = out / "home", (out / "agent").resolve()
    (home / "sav").mkdir(parents=True)
    directory.mkdir()
    shutil.copyfile(QUIET_HOME / "mednafen.cfg", home / "mednafen.cfg")
    (home / "firmware").symlink_to(Path("local/mednafen/firmware").resolve())
    pad = {
        f"ss.input.port1.gamepad.{k}": f"keyboard 0x0 {c}" for k, (_, c) in KEYS.items()
    }
    apply_settings(home / "mednafen.cfg", {"ss.cart": "extram4", **pad})
    env = {
        **os.environ,
        "MEDNAFEN_HOME": str(home.resolve()),
        "MEDNAFEN_AGENT_DIR": str(directory),
    }
    with (out / "mednafen.log").open("wb") as log:
        game = subprocess.Popen(
            [str(BINARY), str(next(IMAGE.rglob("*.cue")))],
            env=env,
            stdout=log,
            stderr=log,
        )
    agent = Agent(directory, timeout=20.0)
    for _ in range(60):
        try:
            agent.status()
            time.sleep(1)
            return game, agent
        except AgentError:
            time.sleep(0.5)
    game.terminate()
    raise SystemExit("Mednafen did not answer")


def word(agent: Agent, address: int) -> int:
    return int.from_bytes(agent.bus_read(address, 2), "big")


def step(agent: Agent, count: int) -> None:
    agent.frames(count)
    agent.wait_halted(20)


def load(agent: Agent, state: Path, setting: int) -> None:
    agent.run()  # the agent loads only while running
    agent.loadstate(state)
    agent.pause()
    agent.bus_write(SETTING, bytes([setting]))
    agent.clear_events()


def starts(agent: Agent) -> list[tuple[int, str]]:
    """(frame, type) of every flash started since the last load."""
    found = re.findall(r"frame=(\d+) .*? PC=(\w+)", "\n".join(agent.events()))
    return [(int(f), STARTS[pc]) for f, pc in found if pc in STARTS]


def land(game: subprocess.Popen[bytes], agent: Agent, state: Path, kept: Path) -> None:
    keys = "".join(
        f'key down "{KEYS[k][0]}"\ndelay 0.05\nkey up "{KEYS[k][0]}"\ndelay 0.04\n'
        for k in INPUT
    )
    for _ in range(12):
        load(agent, state, 1)
        step(agent, 40)
        agent.bus_write(LEVEL, b"\x03")
        beside = word(agent, MY_X) + 0x48
        agent.bus_write(THEIR_X, beside.to_bytes(2, "big"))
        activate(game.pid)
        time.sleep(0.3)
        agent.run()
        osascript(f'tell application "System Events"\n{keys}end tell')
        kept.unlink(missing_ok=True)
        agent.savestate(kept)
        agent.pause()
        step(agent, 130)
        if any(kind == "0" for _, kind in starts(agent)):
            return
    raise SystemExit("the move never landed")


def move(out: Path, state: Path) -> None:
    game, agent = start(out)
    kept, previous = (out / "move.mcs").resolve(), frontmost_pid()
    try:
        agent.bpmode("log")
        agent.breakpoints("write", [f"{TYPE:08X}-{TYPE + 1:08X}"])
        land(game, agent, state, kept)
        with contextlib.suppress(RuntimeError):  # that program may have closed
            activate(previous)
        for name, setting, vitality in (
            ("OFF, survives", 1, 0x90),
            ("ON, survives", 0, 0x90),
            ("OFF, finished", 1, 0x1F),
            ("ON, finished", 0, 0x1F),
        ):
            load(agent, kept, setting)
            agent.bus_write(VITALITY[0], vitality.to_bytes(2, "big"))
            while not starts(agent):
                step(agent, 2)
            base, last = starts(agent)[0][0], None
            print(name)
            for i in range(90):
                frame = int(agent.status()["frame"]) - base
                shown = word(agent, COLOUR) if word(agent, ENABLE) else None
                now = (word(agent, TYPE), shown, word(agent, VITALITY[0]))
                if now != last:
                    colour = "off" if shown is None else f"{shown:04X}"
                    print(f"  {frame}: type {now[0]}, {colour}, vitality {now[2]}")
                last = now
                if i % 6 == 0:
                    agent.screenshot(out / f"{name.replace(', ', '_')}_{frame:03d}.png")
                step(agent, 1)
            print(
                "  starts", [(f - base, kind) for f, kind in starts(agent)], flush=True
            )
    finally:
        game.terminate()
        game.wait(20)


def quote(out: Path, state: Path, setting: int) -> None:
    game, agent = start(out)
    try:
        agent.bpmode("log")
        agent.breakpoints("write", [f"{TYPE:08X}-{TYPE + 1:08X}"])
        load(agent, state, setting)
        base = int(agent.status()["frame"])
        seen = 0
        for done in range(15, 1636, 15):
            for address in VITALITY:
                agent.bus_write(address, b"\0\0")
            step(agent, 15)
            agent.screenshot(out / f"f{done:05d}.png")
            for frame, kind in starts(agent)[seen:]:
                print(f"{frame - base}: type {kind} started", flush=True)
            seen = len(starts(agent))
    finally:
        game.terminate()
        game.wait(20)


if __name__ == "__main__":
    OUT = Path(sys.argv[2])
    OUT.mkdir(parents=True, exist_ok=False)
    if sys.argv[1] == "move":
        move(OUT, Path(sys.argv[3]))
    else:
        quote(OUT, Path(sys.argv[3]), int(sys.argv[4]))
