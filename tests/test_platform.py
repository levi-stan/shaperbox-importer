"""Unit tests for the cross-platform (macOS/Windows) pure helpers.

Like test_format.py, these avoid importing pedalboard or touching a real
ShaperBox install so they run in CI on both macos-latest and windows-latest
without the plugin or a license.
"""

from __future__ import annotations

import pathlib

from shaperbox_importer.cli import (
    DAW_PROCESS_HINTS,
    _default_data_dir,
    _default_plugin_path,
    _match_daw_hints,
    _parse_tasklist_csv,
)


class TestDefaultDataDir:
    def test_windows_uses_appdata(self, monkeypatch):
        monkeypatch.setattr("shaperbox_importer.cli.sys.platform", "win32")
        monkeypatch.setenv("APPDATA", r"C:\Users\test\AppData\Roaming")
        assert _default_data_dir() == pathlib.Path(
            r"C:\Users\test\AppData\Roaming/Cableguys/ShaperBox3"
        )

    def test_windows_falls_back_when_appdata_unset(self, monkeypatch):
        monkeypatch.setattr("shaperbox_importer.cli.sys.platform", "win32")
        monkeypatch.delenv("APPDATA", raising=False)
        result = _default_data_dir()
        assert result == pathlib.Path.home() / "AppData/Roaming/Cableguys/ShaperBox3"

    def test_macos_uses_library(self, monkeypatch):
        monkeypatch.setattr("shaperbox_importer.cli.sys.platform", "darwin")
        assert _default_data_dir() == pathlib.Path.home() / "Library/Cableguys/ShaperBox3"


class TestDefaultPluginPath:
    def test_windows_uses_common_program_files(self, monkeypatch):
        monkeypatch.setattr("shaperbox_importer.cli.sys.platform", "win32")
        monkeypatch.setenv("COMMONPROGRAMFILES", r"C:\Program Files\Common Files")
        assert _default_plugin_path() == pathlib.Path(
            r"C:\Program Files\Common Files/VST3/ShaperBox 3.vst3"
        )

    def test_macos_uses_library_plugins(self, monkeypatch):
        monkeypatch.setattr("shaperbox_importer.cli.sys.platform", "darwin")
        assert _default_plugin_path() == pathlib.Path(
            "/Library/Audio/Plug-Ins/VST3/ShaperBox 3.vst3"
        )


class TestParseTasklistCsv:
    def test_extracts_image_name_column(self):
        output = (
            '"FL64.exe","1234","Console","1","512,345 K"\r\n'
            '"ShaperBox 3.exe","5678","Console","1","128,000 K"\r\n'
        )
        assert _parse_tasklist_csv(output) == ["FL64.exe", "ShaperBox 3.exe"]

    def test_ignores_blank_lines(self):
        output = '"Explorer.exe","1","Console","1","1 K"\r\n\r\n'
        assert _parse_tasklist_csv(output) == ["Explorer.exe"]

    def test_empty_output(self):
        assert _parse_tasklist_csv("") == []


class TestMatchDawHints:
    def test_matches_known_daw_process(self):
        assert _match_daw_hints(["Reaper.exe", "notepad.exe"]) == ["Reaper.exe"]

    def test_matches_fl_studio_windows_process_name(self):
        # FL Studio's actual Windows process is FL64.exe, not "FL Studio.exe".
        assert _match_daw_hints(["FL64.exe", "notepad.exe"]) == ["FL64.exe"]

    def test_case_insensitive(self):
        assert _match_daw_hints(["Ableton Live 12"]) == ["Ableton Live 12"]

    def test_excludes_self(self):
        assert _match_daw_hints(["shaperbox-import (this tool)"]) == []

    def test_all_hints_are_lowercase(self):
        # _match_daw_hints lowercases the candidate line but not the hints —
        # if a hint ever gets added with uppercase it would silently stop matching.
        assert all(hint == hint.lower() for hint in DAW_PROCESS_HINTS)

    def test_no_matches_returns_empty(self):
        assert _match_daw_hints(["notepad.exe", "explorer.exe"]) == []
