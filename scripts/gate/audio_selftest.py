"""Exercise the actual restore script with local bytes and no network tools."""

from __future__ import annotations

import hashlib
import os
import shlex
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class AudioRestoreTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.script = self.root / "scripts/fetch_audio.sh"
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / self.script.name, self.script)
        self.audio = self.root / "data/Item with spaces/audio/example.m4a"
        self.audio.parent.mkdir(parents=True)
        self.partial = self.audio.with_suffix(".m4a.part")
        self.partial.write_bytes(b"another transfer")
        digest = hashlib.sha256(b"audio").hexdigest()
        (self.root / "data/audio-manifest.tsv").write_text(
            "asset\tbytes\tsha256\tpath\n"
            f"asset.m4a\t5\t{digest}\t{self.audio.relative_to(self.root)}\n",
            encoding="utf-8",
        )
        # Restrict PATH so the fallback cannot accidentally use a system sha256sum
        # and even a broken fixture cannot fall through to a real curl.
        for command in ("dirname", "tail", "grep", "mkdir", "mktemp", "mv", "rm"):
            self.tool(command, f'exec {shlex.quote(shutil.which(command))} "$@"')
        self.tool(
            "curl",
            'test "$4" = -o && test -f "$5" || exit 9\n'
            'printf "%s\\n" "$5" >> calls\n'
            'printf %s "$PAYLOAD" > "$5"',
        )

    def tool(self, name: str, body: str) -> None:
        file = self.bin / name
        file.write_text("#!/bin/sh\nset -eu\n" + body + "\n", encoding="utf-8")
        file.chmod(0o700)

    def restore(self, payload: str = "audio") -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [shutil.which("bash"), str(self.script), "Item with spaces"],
            cwd=self.root,
            timeout=10,
            text=True,
            capture_output=True,
            env={**os.environ, "PATH": str(self.bin), "PAYLOAD": payload},
        )

    def check_files(self, expected: bytes | None) -> None:
        self.assertEqual(self.partial.read_bytes(), b"another transfer")
        files = {self.partial}
        if expected is not None:
            self.assertEqual(self.audio.read_bytes(), expected)
            files.add(self.audio)
        self.assertEqual(set(self.audio.parent.iterdir()), files)

    def install_hash_only_sha256sum(self) -> None:
        sha = shutil.which("sha256sum")
        hash_file = (
            f'{shlex.quote(sha)} "$1"'
            if sha
            else f'{shlex.quote(shutil.which("shasum"))} -a 256 "$1"'
        )
        self.tool("sha256sum", f'test "$#" = 1 || exit 2\nexec {hash_file}')

    def test_hash_only_sha256sum_and_skip_verified_file(self) -> None:
        self.install_hash_only_sha256sum()
        for payload in ("audio", "must not be fetched"):
            result = self.restore(payload)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.check_files(b"audio")
        outputs = (self.root / "calls").read_text().splitlines()
        self.assertEqual(len(outputs), 1)
        temporary = self.root / outputs[0]
        self.assertEqual(temporary.parent, self.audio.parent)
        self.assertNotIn(temporary, (self.audio, self.partial))

    def test_shasum_fallback_and_failed_download_preserve_existing_file(self) -> None:
        sha = shutil.which("shasum")
        if sha:
            self.tool("shasum", f'exec {shlex.quote(sha)} "$@"')
        else:
            self.tool(
                "shasum",
                f'test "$1 $2" = "-a 256"\nexec {shlex.quote(shutil.which("sha256sum"))} "$3"',
            )
        self.audio.write_bytes(b"old")
        result = self.restore("wrong bytes")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("checksum mismatch", result.stderr)
        self.check_files(b"old")
        result = self.restore()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.check_files(b"audio")

    def test_transfer_error_cleans_partial_file(self) -> None:
        self.tool("curl", 'printf partial > "$5"\nexit 22')
        self.assertEqual(self.restore().returncode, 22)
        self.check_files(None)

    def test_transfer_error_before_open_preserves_other_partial_and_destination(self) -> None:
        self.audio.write_bytes(b"old")
        self.install_hash_only_sha256sum()
        self.tool("curl", "exit 22")
        self.assertEqual(self.restore().returncode, 22)
        self.check_files(b"old")

    def test_rename_failure_cleans_only_the_verified_temporary_file(self) -> None:
        self.audio.write_bytes(b"old")
        self.install_hash_only_sha256sum()
        self.tool("mv", "exit 17")
        self.assertEqual(self.restore().returncode, 17)
        self.check_files(b"old")


if __name__ == "__main__":
    unittest.main()
