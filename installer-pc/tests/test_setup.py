"""Tests for the psp-reborn PC setup wizard. Run: python -m unittest discover installer-pc/tests"""

import contextlib
import datetime
import hashlib
import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import psp_reborn_setup as setup  # noqa: E402

FAKE_FILES = {
    "PSP/GAME/FasterARK/EBOOT.PBP": b"eboot",
    "PSP/GAME/CustomIPL/EBOOT.PBP": b"ipl",
    "PSP/GAME/DC10/EBOOT.PBP": b"dc10",
    "PSP/SAVEDATA/ARK_01234/FLASH0.ARK": b"flash0",
}


def make_zip(path, files):
    with zipfile.ZipFile(path, "w") as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    return path


def fake_component(zip_path):
    digest = hashlib.sha256(Path(zip_path).read_bytes()).hexdigest()
    return {
        "id": "fasterark-full",
        "name": "FasterARK (Full)",
        "version": "test",
        "file": Path(zip_path).name,
        "sha256": digest,
        "url": "https://invalid.example/should-not-download",
        "size": Path(zip_path).stat().st_size,
    }


def args(target, backup_dir, **overrides):
    parsed = setup.build_parser().parse_args(
        ["--target", str(target), "--backup-dir", str(backup_dir), "--yes"]
    )
    for key, value in overrides.items():
        setattr(parsed, key, value)
    return parsed


class TempDirTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.stick = self.tmp / "stick"
        (self.stick / "PSP" / "GAME").mkdir(parents=True)
        self.downloads = self.tmp / "downloads"
        self.downloads.mkdir()
        self.backups = self.tmp / "backups"
        self.zip_path = make_zip(self.downloads / "FasterARK_psp_full.zip", FAKE_FILES)
        self.component = fake_component(self.zip_path)

    def tearDown(self):
        self._tmp.cleanup()

    def run_setup(self, **overrides):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = setup.run(args(self.stick, self.backups, **overrides), self.downloads, self.component)
        return code, output.getvalue()


class FindCaseInsensitive(TempDirTestCase):
    def test_finds_path_with_different_case(self):
        (self.stick / "PSP" / "SAVEDATA").mkdir()
        self.assertEqual(setup.find_ci(self.stick, "psp/savedata"), self.stick / "PSP" / "SAVEDATA")

    def test_missing_path(self):
        self.assertIsNone(setup.find_ci(self.stick, "PSP/SAVEDATA"))


class DetectExistingCfw(TempDirTestCase):
    def test_clean_stick(self):
        self.assertEqual(setup.detect_existing_cfw(self.stick), [])

    def test_pro_cfw(self):
        (self.stick / "PSP" / "GAME" / "PROUPDATE").mkdir()
        (self.stick / "PSP" / "GAME" / "FastRecovery").mkdir()
        found = [rel for rel, _ in setup.detect_existing_cfw(self.stick)]
        self.assertIn("PSP/GAME/PROUPDATE", found)
        self.assertIn("PSP/GAME/FastRecovery", found)

    def test_ark_savedata_without_fasterark_is_reported(self):
        (self.stick / "PSP" / "SAVEDATA" / "ARK_01234").mkdir(parents=True)
        found = [rel for rel, _ in setup.detect_existing_cfw(self.stick)]
        self.assertIn("PSP/SAVEDATA/ARK_01234", found)

    def test_previous_fasterark_copy_is_not_reported(self):
        (self.stick / "PSP" / "SAVEDATA" / "ARK_01234").mkdir(parents=True)
        (self.stick / "PSP" / "GAME" / "FasterARK").mkdir()
        self.assertEqual(setup.detect_existing_cfw(self.stick), [])


class SafeExtract(TempDirTestCase):
    def test_rejects_path_traversal(self):
        bad = make_zip(self.tmp / "bad.zip", {"../evil.txt": b"x"})
        with zipfile.ZipFile(bad) as archive:
            with self.assertRaises(setup.SetupError):
                list(setup.safe_members(archive, self.stick))
        self.assertFalse((self.tmp / "evil.txt").exists())

    def test_dry_run_writes_nothing(self):
        with contextlib.redirect_stdout(io.StringIO()):
            setup.extract(self.zip_path, self.stick, dry_run=True)
        self.assertIsNone(setup.find_ci(self.stick, "PSP/GAME/FasterARK"))


class Backup(TempDirTestCase):
    def test_backs_up_saves_and_plugins(self):
        save = self.stick / "PSP" / "SAVEDATA" / "GAME00001"
        save.mkdir(parents=True)
        (save / "DATA.BIN").write_bytes(b"save")
        (self.stick / "seplugins").mkdir()
        (self.stick / "seplugins" / "game.txt").write_text("plugin")
        with contextlib.redirect_stdout(io.StringIO()):
            zip_path = setup.backup(self.stick, self.backups, now=datetime.datetime(2026, 12, 4, 12, 0, 0))
        self.assertEqual(zip_path.name, "psp-backup-20261204-120000.zip")
        with zipfile.ZipFile(zip_path) as archive:
            names = set(archive.namelist())
        self.assertIn("PSP/SAVEDATA/GAME00001/DATA.BIN", names)
        self.assertIn("SEPLUGINS/game.txt", names)

    def test_nothing_to_back_up(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertIsNone(setup.backup(self.stick, self.backups))


class ComponentFile(TempDirTestCase):
    def test_uses_verified_download_without_network(self):
        path = setup.get_component_file(self.component, self.downloads, log=lambda *_: None)
        self.assertEqual(path, self.zip_path)


class FullRun(TempDirTestCase):
    def test_installs_on_clean_stick(self):
        code, output = self.run_setup()
        self.assertEqual(code, 0)
        self.assertEqual(setup.verify(self.stick, "full"), [])
        self.assertIn("Next steps on the PSP", output)

    def test_dry_run_changes_nothing(self):
        code, output = self.run_setup(dry_run=True)
        self.assertEqual(code, 0)
        self.assertIn("Nothing was changed", output)
        self.assertIsNone(setup.find_ci(self.stick, "PSP/GAME/FasterARK"))
        self.assertFalse(self.backups.exists())

    def test_stops_on_existing_cfw(self):
        (self.stick / "PSP" / "GAME" / "PROUPDATE").mkdir()
        with self.assertRaises(setup.SetupError):
            self.run_setup()
        self.assertIsNone(setup.find_ci(self.stick, "PSP/GAME/FasterARK"))

    def test_existing_cfw_allowed_with_flag(self):
        (self.stick / "PSP" / "GAME" / "PROUPDATE").mkdir()
        code, _ = self.run_setup(allow_existing_cfw=True)
        self.assertEqual(code, 0)

    def test_creates_backup_before_copy(self):
        save = self.stick / "PSP" / "SAVEDATA" / "GAME00001"
        save.mkdir(parents=True)
        (save / "DATA.BIN").write_bytes(b"save")
        self.run_setup()
        self.assertEqual(len(list(self.backups.glob("psp-backup-*.zip"))), 1)


if __name__ == "__main__":
    unittest.main()
