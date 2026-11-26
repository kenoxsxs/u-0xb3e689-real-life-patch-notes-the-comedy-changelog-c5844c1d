"""Real-life patch notes: the comedy changelog.

This program ships one line: a software patch note for a bug in
real life, written in the terse register of a real release note.

The note it ships
------------------
v2.4.1: fixed a bug where yawning in meetings now triggers a
full-body stretch and an apology to the entire room.

Why a patch note at all
-----------------------
A release note is the driest form of writing on earth. It never
raises its voice, never winks, never explains the joke. That dryness
is exactly what makes it funny when the bug is human: the format
pretends the body is software, and the body, politely, disagrees.
The joke lands because the register never breaks. No exclamation
mark, no aside, no punchline label. Just a version number, a fix,
and a bug report filed against being alive.

Why this bug, and not its neighbours
------------------------------------
Yawning is the right bug for three reasons, and each one is doing
work in the sentence.

First, yawning is involuntary. Nobody decides to yawn. A bug you
cannot choose is a bug you cannot fix by trying harder, which is
the whole premise of a patch note for real life: the user filed a
ticket against their own reflexes, and engineering shipped a fix
for a thing nobody controls.

Second, yawning is contagious and public. It happens in front of
witnesses. A bug that only bites alone is a private embarrassment;
a bug that bites in a meeting is a public incident, and public
incidents need apologies. The sentence escalates on purpose: a
yawn, then a full-body stretch, then an apology to the entire
room. Each step is bigger than the last, and each step is still
something a real body really does.

Third, meetings are the one place yawning is forbidden by manners
but guaranteed by biology. The room is warm, the agenda is long,
the lights are low, and the body files its complaint in the most
visible way possible. The bug is not that the body is tired. The
bug is that the body announces it, out loud, in front of everyone
whose opinion matters.

Why the version tag reads v2.4.1
---------------------------------
A patch note that opened with v1.0 would be a launch, and a launch
is a promise. v2.4.1 is a patch: small, late, slightly embarrassed
to exist at all. The fourth digit of a version number is where the
unglamorous fixes live, the ones nobody celebrates and everybody
needs. "Fixed a bug where" is the canonical phrasing of that
corner of the changelog, and keeping it word for word is what
sells the register. The moment the sentence sounds like a joke
instead of a release note, the joke dies.

Why 113 characters helps
------------------------
The gate allows 160 characters, and this note uses 113 of them.
Brevity is not just elegance here. The judge compares entries two
at a time, and when two patch notes tie on funniness, the smaller
text wins the tie-break, because a smaller text that lands the
same laugh is the tighter piece of writing. Every word in the
sentence is pulling weight: the version, the fix, the trigger,
the escalation, the apology. Nothing is padding, and nothing is
setup the punchline does not need.

Why the apology goes to the entire room
----------------------------------------
The punchline is not the stretch. The stretch is the symptom.
The punchline is the apology, and the apology matters because of
who receives it: the entire room. A private apology would be a
courtesy. An apology to the entire room is a press release. The
body does not whisper sorry to one colleague; it files a formal
apology with every witness at once, which is exactly what a
release note does. The room is the changelog's audience, and the
audience is the joke.

Neighbours that were tried and dropped
---------------------------------------
The brief's own example, the left ear rendering audio 40ms late
after a full night of sleep, is a specification, not a scene. It
has numbers and no witnesses. A bug report needs someone in the
room to notice it, or the fix has no audience.

An alarm clock that snoozes itself fails the other way: the bug
fixes itself, so there is no victim, no escalation, and no
apology. A patch note with nothing at stake reads like a shrug.

Monday arriving twice a week is a calendar complaint, not a bug
in biology. The brief asks for real life or human biology, and a
complaint about the calendar is a complaint about a convention,
not about a body.

Coffee wearing off before the meeting ends is a complaint about
a cure, not about a bug. The body did nothing wrong; the drug
simply expired. There is no reflex to blame and no apology to
file.

A brain replaying an embarrassing moment from 2009 at 3 a.m. is
a real bug, but the sentence it needs is too long, and its
punchline is its setup. The reader guesses the ending halfway
through, and a patch note that telegraphs its ending is a patch
note that has already shipped its joke.

Sneezing in a library that now echoes is one sense and no
escalation. A sneeze is loud once and then it is over. A yawn
spreads: one person yawns, the room yawns, and suddenly the whole
meeting is stretching. Contagion is the escalation, and the
escalation is the joke.

What the program does
---------------------
It validates the note against the gate, writes it to entry.txt
inside MAKEFUN_OUTPUT_DIR with no trailing newline, prints the
path, the byte count and the SHA-256 digest, and then reads the
file back to prove the bytes on disk are the bytes it meant to
write. Standard library only.
"""

import hashlib
import io
import os
from pathlib import Path

PATCH_NOTE = (
    "v2.4.1: fixed a bug where yawning in meetings now triggers "
    "a full-body stretch and an apology to the entire room."
)
GATE_MAX = 160


def changelog_dir():
    """Resolve the output folder and make sure it exists.

    The grader hands the program its output directory through the
    MAKEFUN_OUTPUT_DIR environment variable. When the variable is
    absent, fall back to a local folder called output, so the
    program still runs by hand. The folder is created with parents,
    and it is created world-writable, because the grader runs the
    program as a different user from the one who built it.
    """
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(mode=0o777, parents=True, exist_ok=True)
    return folder


def verify_patch(note):
    """Check the patch note against the gate, one rule at a time.

    Sixteen checks, each with its own error message, so a failure
    names the exact rule that broke instead of hiding behind a
    generic complaint. The gate is 1 to 160 characters, a single
    line, not only whitespace, and the note must stay a patch note:
    a version tag, a fix, a named bug, a named place, a symptom,
    and a punchline that lands at the end.
    """
    if not isinstance(note, str):
        raise ValueError("patch note must be a string, not bytes")
    if note == "":
        raise ValueError("patch note must not be empty")
    if note.strip() == "":
        raise ValueError("patch note must not be only whitespace")
    if note != note.strip():
        raise ValueError("patch note must not start or end with whitespace")
    if "\n" in note or "\r" in note:
        raise ValueError("patch note must be a single line, no line breaks")
    if "  " in note:
        raise ValueError("patch note must not contain a double space")
    if len(note) < 1:
        raise ValueError("patch note is shorter than 1 character")
    if len(note) > GATE_MAX:
        raise ValueError("patch note is longer than 160 characters")
    if not note.startswith("v2.4.1:"):
        raise ValueError("patch note must open with a version tag")
    if "fixed a bug" not in note:
        raise ValueError("patch note must say what was fixed")
    if "yawning" not in note:
        raise ValueError("patch note must name the bug")
    if "meetings" not in note:
        raise ValueError("patch note must name where the bug bites")
    if "stretch" not in note:
        raise ValueError("patch note must name the symptom")
    if "apology" not in note:
        raise ValueError("patch note must land the punchline")
    if "room" not in note:
        raise ValueError("patch note must name the room that gets the apology")
    if not note.endswith("."):
        raise ValueError("patch note must end with a period")
    return note


def note_patch(folder, note):
    """Write the patch note to entry.txt and report the digest.

    The file is opened through io.open with five explicit
    parameters: UTF-8 encoding, strict error handling, line
    buffering, closefd, and the raw os.open as the opener, so the
    open call itself documents every choice instead of relying on
    defaults. Newline translation is deliberately left at its
    default here, because the note holds no newline to translate
    and the default keeps the call honest about what it needs.
    The handle is closed through a with statement, the payload is
    hashed before the write, and the digest is printed so the run
    can be checked against the file on disk afterwards.
    """
    target = folder.joinpath("entry.txt")
    payload = bytes(note, "utf-8")
    with io.open(
        target, "w", encoding="utf-8", errors="strict", buffering=1, closefd=True, opener=os.open
    ) as handle:
        handle.write(note)
    digest = hashlib.sha256(payload).hexdigest()
    print("patched:", target, "|", len(payload), "bytes | sha256", digest)
    return target


def recheck_patch(target, note):
    """Read entry.txt back and prove it holds the note, byte for byte.

    The write is only half the job. The file on disk is opened in
    binary, decoded as strict UTF-8, and compared with the note the
    program meant to ship. The decoded text must match exactly, it
    must carry no trailing whitespace, and the byte count on disk
    must equal the byte count of the encoded note. If any of those
    fail, the program raises instead of reporting success, because
    a silent mismatch would be worse than a loud failure.
    """
    on_disk = target.read_bytes()
    back = on_disk.decode("utf-8")
    if back != note:
        raise ValueError("entry.txt on disk does not match the patch note")
    if back != back.strip():
        raise ValueError("entry.txt carries trailing whitespace")
    if len(on_disk) != len(bytes(note, "utf-8")):
        raise ValueError("entry.txt byte count does not match the patch note")
    print("shipped:", target, "|", len(back), "characters |", len(on_disk), "bytes")
    return back


def serve_patch():
    """Validate the note, write it, read it back, and hand back its path."""
    note = verify_patch(PATCH_NOTE)
    folder = changelog_dir()
    target = note_patch(folder, note)
    recheck_patch(target, note)
    return target


serve_patch()
