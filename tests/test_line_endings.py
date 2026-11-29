from __future__ import annotations

import os
import subprocess
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


class LineEndingTests(unittest.TestCase):
    def test_checkout_uses_lf_for_code_and_preserves_pinned_data_bytes(self) -> None:
        maintained = [
            "cusp/example.py", "docs/example.md", ".github/workflows/example.yml",
            "PROCESS_SCRIPT_METADATA.csv", "data/cusp_sources_bibtex.csv",
            "tests/fixtures/grids/example.geojson",
        ]
        pinned = [
            "data/Streletskiy_2026/CALM_Sites_Data.csv",
            "data/Yukon_Permafrost_Database/PFT_LOCATIONS.CSV",
            "data/Yukon_Permafrost_Database/thermal_annual_audit.csv",
        ]
        archived = [
            "exports/archived/v1.0/RELEASE_INFO.md",
            "exports/archived/v1.1/cusp_v1.1.csv",
        ]
        original = b"first,second\r\nexample,value\r\n"
        for autocrlf in ("true", "false"):
            with self.subTest(autocrlf=autocrlf), tempfile.TemporaryDirectory() as temporary:
                directory = Path(temporary)
                environment = {
                    key: value for key, value in os.environ.items()
                    if key not in {"GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"}
                }

                def git(*arguments: str, input_bytes: bytes | None = None) -> bytes:
                    result = subprocess.run(
                        ["git", "-C", str(directory), *arguments], input=input_bytes,
                        capture_output=True, check=True, env=environment,
                    )
                    return result.stdout

                git("init", "--quiet")
                git("config", "core.autocrlf", autocrlf)
                (directory / ".gitattributes").write_bytes((REPO_ROOT / ".gitattributes").read_bytes())
                for name in maintained + pinned:
                    path = directory / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(original)
                git("add", "--", ".gitattributes", *maintained, *pinned)

                # Existing archives can contain historical CRLF blobs. Install
                # their original bytes directly, as a clone would receive them.
                blob = git("hash-object", "-w", "--stdin", input_bytes=original).decode().strip()
                for name in archived:
                    git("update-index", "--add", "--cacheinfo", "100644", blob, name)
                # Exercise a fresh checkout rather than Git's stat-cache shortcut
                # for files that were just added from the working directory.
                for name in maintained + pinned:
                    (directory / name).unlink()
                git("checkout-index", "--force", "--all")

                for name in maintained:
                    with self.subTest(path=name):
                        self.assertEqual((directory / name).read_bytes(), original.replace(b"\r\n", b"\n"))
                for name in pinned + archived:
                    with self.subTest(path=name):
                        self.assertEqual((directory / name).read_bytes(), original)
                        self.assertEqual(git("show", f":{name}"), original)


if __name__ == "__main__":
    unittest.main()
