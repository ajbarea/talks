"""Unit tests for talk rehearsal audio generation and WebVTT captioning."""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

spec = importlib.util.spec_from_file_location("talks_tts", ROOT / "scripts" / "tts.py")
assert spec and spec.loader
tts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tts)


def test_format_vtt_ts_produces_w3c_period_format() -> None:
    assert tts.format_vtt_ts(0.0) == "00:00:00.000"
    assert tts.format_vtt_ts(14.04) == "00:00:14.040"
    assert tts.format_vtt_ts(75.5) == "00:01:15.500"
    assert tts.format_vtt_ts(3665.123) == "01:01:05.123"
    # Never commas
    assert "," not in tts.format_vtt_ts(12.345)


def test_format_vtt_ts_handles_negative_values() -> None:
    assert tts.format_vtt_ts(-5.0) == "00:00:00.000"


def test_parse_script_text_extracts_clean_narration() -> None:
    sample = """# Deck Title

<!-- Comment line that should be skipped -->

## 1. Welcome

Hi, I am AJ.
Today we talk about Sphragis.

## 2. Six Parts

Six parts.
▶ The bigger problem, and ▶ where this connects.
<!-- another comment -->

## 3. Empty Slide
"""
    slides = tts.parse_script_text(sample)
    assert len(slides) == 2
    assert slides[0][0] == "1. Welcome"
    assert slides[0][1] == "Hi, I am AJ. Today we talk about Sphragis."
    assert slides[1][0] == "2. Six Parts"
    assert slides[1][1] == "Six parts. The bigger problem, and where this connects."
    assert "▶" not in slides[1][1]
    assert "<!--" not in slides[1][1]


def test_build_vtt_cues_includes_chime_sound_effects() -> None:
    slides = [
        ("1. Intro", "Welcome everyone."),
        ("2. Background", "Here is the context."),
    ]
    durations = [5.0, 8.0]
    chime_dur = 0.45
    vtt = tts.build_vtt_cues(slides, durations, chime_dur=chime_dur, include_chime=True)

    assert vtt.startswith("WEBVTT\n")
    # Slide 1 cue
    assert "1\n00:00:00.000 --> 00:00:05.000\nWelcome everyone." in vtt
    # Chime sound effect cue
    assert "2\n00:00:05.300 --> 00:00:05.750\n[Slide change chime]" in vtt
    # Slide 2 cue
    assert "3\n00:00:06.150 --> 00:00:14.150\nHere is the context." in vtt


def test_build_vtt_cues_without_chime() -> None:
    slides = [
        ("1. Intro", "Welcome everyone."),
        ("2. Background", "Here is the context."),
    ]
    durations = [4.0, 6.0]
    vtt = tts.build_vtt_cues(slides, durations, chime_dur=0.0, include_chime=False)

    assert "[Slide change chime]" not in vtt
    assert "1\n00:00:00.000 --> 00:00:04.000\nWelcome everyone." in vtt
    assert "2\n00:00:04.300 --> 00:00:10.300\nHere is the context." in vtt


def test_detect_engine_resolves_expected_defaults() -> None:
    assert tts.detect_engine("keryx", None) == "keryx"
    assert tts.detect_engine("edge-tts", None) == "edge-tts"
    assert tts.detect_engine("auto", "en-GB-SoniaNeural") == "edge-tts"
    assert tts.detect_engine("auto", "en-US-GuyNeural") == "edge-tts"


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs ffmpeg")
def test_an_mp3_clip_and_the_wav_chime_join_without_losing_either(tmp_path):
    def tone(path, seconds):
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", f"sine=f=440:d={seconds}", "-ar", "24000", "-ac", "1", str(path)],
            check=True,
            capture_output=True,
        )

    tone(tmp_path / "a.mp3", 1.0)  # edge-tts writes MP3
    tone(tmp_path / "b.wav", 0.5)  # the chime and silences are WAV
    tone(tmp_path / "c.mp3", 1.0)
    parts = [tts.to_wav(tmp_path / n, tmp_path / f"{n}.24k.wav") for n in ("a.mp3", "b.wav", "c.mp3")]
    listing = tmp_path / "list.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
    out = tmp_path / "talk.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c:a", "libmp3lame", str(out)],
        check=True,
        capture_output=True,
    )
    assert abs(tts.get_duration(out) - 2.5) < 0.15


def _make_tone(path: Path, seconds: float, *, rate: int = 44100, channels: int = 2) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "lavfi",
            "-i",
            f"sine=f=440:d={seconds}",
            "-ar",
            str(rate),
            "-ac",
            str(channels),
            str(path),
        ],
        check=True,
        capture_output=True,
    )


def _write_keryx_stub(stub_path: Path, template_wav: Path) -> None:
    stub_path.write_text(
        f"""#!{sys.executable}
import shutil
import sys

out = sys.argv[sys.argv.index("--out") + 1]
shutil.copyfile({str(template_wav)!r}, out)
""",
        encoding="utf-8",
    )
    stub_path.chmod(0o755)


def _count_silences(audio_path: Path) -> int:
    res = subprocess.run(
        ["ffmpeg", "-i", str(audio_path), "-af", "silencedetect=noise=-35dB:d=0.2", "-f", "null", "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    return len(re.findall(r"silence_end:", res.stderr))


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs ffmpeg")
@pytest.mark.parametrize("engine", ["keryx", "edge-tts"])
def test_main_wiring_keeps_chimes_and_silences(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, engine: str) -> None:
    talk_dir = tmp_path / "mini-talk"
    talk_dir.mkdir()
    (talk_dir / "script.md").write_text(
        "# Mini\n\n## 1. One\nFirst slide.\n\n## 2. Two\nSecond slide.\n\n## 3. Three\nThird slide.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(tts, "ROOT", tmp_path)

    if engine == "keryx":
        sample = tmp_path / "sample.wav"
        _make_tone(sample, 1.0, rate=44100, channels=2)
        stub = tmp_path / "keryx-stub"
        _write_keryx_stub(stub, sample)
        monkeypatch.setenv("KERYX_BIN", str(stub))
    else:
        sample = tmp_path / "sample.mp3"
        _make_tone(sample, 1.0, rate=24000, channels=1)
        fake_edge = types.ModuleType("edge_tts")

        class _Communicate:
            def __init__(self, text: str, voice: str, rate: str = "+0%") -> None:
                pass

            async def save(self, out_path: str) -> None:
                shutil.copyfile(sample, out_path)

        fake_edge.Communicate = _Communicate  # type: ignore[attr-defined]
        monkeypatch.setitem(sys.modules, "edge_tts", fake_edge)

    assert tts.main(["mini-talk", "--engine", engine]) == 0

    out_mp3 = talk_dir / "talk.mp3"
    out_vtt = talk_dir / "talk.vtt"
    chime_wav = talk_dir / "slide_chime.wav"
    assert out_mp3.is_file()
    assert out_vtt.is_file()
    assert chime_wav.is_file()

    # 3 slides -> 2 transitions, each with 0.3s lead silence + chime + 0.4s trail silence (4 gaps total)
    chime_dur = tts.get_duration(chime_wav)
    expected_dur = 3 * 1.0 + 2 * (0.3 + chime_dur + 0.4)
    assert abs(tts.get_duration(out_mp3) - expected_dur) < 0.25
    assert _count_silences(out_mp3) == 4
    vtt = out_vtt.read_text(encoding="utf-8")
    assert vtt.count("[Slide change chime]") == 2


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs ffmpeg")
def test_main_handles_100_plus_slides_without_name_clash(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    n_slides = 102
    talk_dir = tmp_path / "long-talk"
    talk_dir.mkdir()
    script = "# Long\n\n" + "\n\n".join(f"## {i}. Slide {i}\nLine {i}." for i in range(1, n_slides + 1)) + "\n"
    (talk_dir / "script.md").write_text(script, encoding="utf-8")

    sample = tmp_path / "short.wav"
    _make_tone(sample, 0.1, rate=44100, channels=2)
    stub = tmp_path / "keryx-stub"
    _write_keryx_stub(stub, sample)
    monkeypatch.setenv("KERYX_BIN", str(stub))
    monkeypatch.setattr(tts, "ROOT", tmp_path)

    assert tts.main(["long-talk", "--engine", "keryx", "--no-chime"]) == 0

    out_mp3 = talk_dir / "talk.mp3"
    assert out_mp3.is_file()
    # 102 * 0.1s + 101 * 0.3s = 40.5s (MP3 padding adds ~0.06s); a dropped or duplicated
    # slide moves it by 0.4s (the clip plus its silence)
    assert abs(tts.get_duration(out_mp3) - 40.5) < 0.2
    vtt = (talk_dir / "talk.vtt").read_text(encoding="utf-8")
    assert f"\n{n_slides}\n" in vtt


def test_to_wav_rejects_same_source_and_destination(tmp_path: Path) -> None:
    p = tmp_path / "slide_100.wav"
    p.write_bytes(b"")
    with pytest.raises(ValueError, match="must differ"):
        tts.to_wav(p, p)


@pytest.mark.skipif(shutil.which("git") is None or shutil.which("uv") is None, reason="needs git and uv")
def test_find_keryx_command_resolves_sibling_from_worktree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("KERYX_BIN", raising=False)
    # Run from a git hook, these would point the setup's git calls at the real talks repo.
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"):
        monkeypatch.delenv(var, raising=False)

    workspace = tmp_path / "ws"
    main_talks = workspace / "talks"
    keryx_dir = workspace / "keryx"
    main_talks.mkdir(parents=True)
    keryx_dir.mkdir(parents=True)
    (keryx_dir / "pyproject.toml").write_text("[project]\nname = 'keryx'\nversion = '0'\n", encoding="utf-8")

    (main_talks / "README.md").write_text("talks\n", encoding="utf-8")
    git_cfg = ["-c", "user.name=Test", "-c", "user.email=test@example.com"]
    subprocess.run(["git", "-C", str(main_talks), "init"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(main_talks), "add", "README.md"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(main_talks), *git_cfg, "commit", "-m", "init"], check=True, capture_output=True)

    worktree = main_talks / ".claude" / "worktrees" / "wt-152"
    subprocess.run(
        ["git", "-C", str(main_talks), "worktree", "add", "-b", "wt-branch", str(worktree)],
        check=True,
        capture_output=True,
    )

    monkeypatch.setattr(tts, "ROOT", worktree)
    cmd = tts.find_keryx_command()
    assert cmd == ["uv", "run", "--project", str(keryx_dir.resolve()), "keryx"]

    # A talks worktree named keryx sits beside the worktree and has a pyproject.toml;
    # the main checkout's sibling must still win.
    decoy = main_talks / ".claude" / "worktrees" / "keryx"
    decoy.mkdir()
    (decoy / "pyproject.toml").write_text("[project]\nname = 'talks'\nversion = '0'\n", encoding="utf-8")
    assert tts.find_keryx_command() == ["uv", "run", "--project", str(keryx_dir.resolve()), "keryx"]

    # Non-git directory without a sibling checkout or PATH binary returns None
    isolated = tmp_path / "isolated"
    isolated.mkdir()
    real_which = shutil.which
    monkeypatch.setattr(tts.shutil, "which", lambda name: None if name == "keryx" else real_which(name))
    assert tts.find_keryx_command(isolated) is None
