"""Write video 03's sound effects as one WAV, placed from the cut list.

    uv run --no-project --with numpy python3 sfx.py CUT.json OUT.wav

Every sound is synthesised here, so there is nothing to license. Times are seconds into a scene,
so a retake with new in and out points moves them. The Short's come from short-times.json.
"""

import json
import sys
import wave
from pathlib import Path

import numpy as np

RATE = 48000
DESK = {"s1", "s4", "s5", "s8", "s11", "s13", "s14", "s15"}
CUES = [
    *[("s1", t, "pop") for t in (0.55, 0.95, 1.35, 1.75, 2.15)],
    ("s2", 7.0, "blip"),
    ("s5", 2.9, "blip"),
    *[("s5", 6.35 + i * 0.13, "pop") for i in range(5)],
    ("s7", 2.64, "blip"),
    ("s7", 4.74, "blip"),
    ("s7", 6.62, "blip"),
    ("s8", 4.95, "chime"),
    *[("s10", t, "blip") for t in (2.65, 4.5, 6.6)],
    ("s11", 4.38, "clunk"),
    ("s12", 0.9, "low"),
    ("s13", 5.7, "pop"),
    *[("s14", t, "blip") for t in (5.3, 5.9, 6.5)],
    ("s15", 0.35, "chime"),
]


def short_cues(times: dict) -> list[tuple[str, float, str]]:
    """Return the Short's cues, placed from the same times its overlays use."""
    s2, s3, s4, s5 = (times[k] for k in ("S2", "S3", "S4", "S5"))
    return [
        *[("S1", t, "pop") for t in (0.1, 0.5, 0.9, 1.3, 1.7)],
        ("S2", s2["folder"], "blip"),
        *[("S3", t, "blip") for t in s3["lit"]],
        ("S4", s4["check"], "blip"),
        ("S4", s4["gate"] + 0.13, "clunk"),
        ("S5", s5["ask"], "chime"),
        *[("S5", s5["loop"] + i * 0.3, "pop") for i in range(3)],
    ]


def tone(freq: float, length: float, decay: float) -> np.ndarray:
    """Return a sine that starts in 4 ms and dies away."""
    t = np.arange(int(length * RATE)) / RATE
    return np.sin(2 * np.pi * freq * t) * np.exp(-t / decay) * np.minimum(t / 0.004, 1)


def whoosh(rng: np.random.Generator) -> np.ndarray:
    """Return 0.6 s of soft noise whose band rises and falls."""
    n = int(0.6 * RATE)
    spec = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / RATE)
    noise = np.fft.irfft(spec * np.exp(-(((f - 900) / 700) ** 2)), n)
    noise *= np.hanning(n) ** 1.5
    return noise / np.abs(noise).max()


def sounds() -> dict[str, tuple[np.ndarray, float]]:
    """Return each sound with its peak level."""
    chime = np.zeros(int(1.4 * RATE))
    for i, freq in enumerate((784.0, 1046.5, 1318.5)):
        note, at = tone(freq, 1.0, 0.28), int(i * 0.09 * RATE)
        chime[at : at + len(note)] += note
    return {
        "whoosh": (whoosh(np.random.default_rng(3)), 0.085),
        "blip": (tone(1174.7, 0.18, 0.04), 0.06),
        "pop": (tone(520.0, 0.12, 0.025), 0.05),
        "low": (tone(196.0, 0.5, 0.12) + 0.5 * tone(233.1, 0.5, 0.12), 0.09),
        "chime": (chime, 0.06),
        "clunk": (tone(98.0, 0.4, 0.07) + 0.6 * tone(147.0, 0.4, 0.05) + 0.25 * tone(1310.0, 0.4, 0.015), 0.11),
    }


def main() -> None:
    """Place every cue and write a mono 16-bit WAV as long as the cut."""
    cut, out = sys.argv[1:]
    clips = json.loads(Path(cut).read_text())["clips"]
    start, total = {}, 0.0
    for c in clips:
        start[c["name"]] = total
        total += c["out"] - c["in"]
    mix, bank = np.zeros(int(total * RATE) + RATE * 2), sounds()
    short = "S1" in start
    cues = short_cues(json.loads((Path(__file__).parent / "short-times.json").read_text())) if short else CUES
    placed = [(start[s] + t, kind) for s, t, kind in cues]
    names = [c["name"] for c in clips]
    joins = zip(names, names[1:], strict=False)
    placed += [(start[b] - 0.3, "whoosh") for a, b in joins if short or (a in DESK) != (b in DESK)]
    for at, kind in placed:
        wav, peak = bank[kind]
        i = int(at * RATE)
        mix[i : i + len(wav)] += wav / np.abs(wav).max() * peak
    pcm = (np.clip(mix[: int(total * RATE)], -1, 1) * 32767).astype("<i2")
    with wave.open(out, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(pcm.tobytes())
    print(f"{len(placed)} sounds, {total:.3f} s, peak {np.abs(mix).max():.3f}")


if __name__ == "__main__":
    main()
