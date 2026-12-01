"""Check the example's dependencies against the London Project manifest."""

import json
from pathlib import Path
import subprocess
import tomllib
import unittest


EXAMPLE = Path(__file__).resolve().parents[1]
PIECES = ("clerkenwell", "clapham")


def piece_sources():
    """The git source of each piece's release named in london.toml, by piece."""
    pieces = tomllib.loads((EXAMPLE.parents[1] / "london.toml").read_text())["piece"]
    return {
        name: f"git+https://github.com/{pieces[name]['repository']}?tag={pieces[name]['tag']}"
        for name in PIECES
    }


class ReleaseContract(unittest.TestCase):
    def test_each_piece_is_taken_from_the_declared_release(self):
        sources = piece_sources()
        metadata = json.loads(subprocess.check_output(
            ["cargo", "metadata", "--no-deps", "--locked", "--offline", "--format-version", "1"],
            cwd=EXAMPLE,
            text=True,
        ))
        app = next(package for package in metadata["packages"] if package["name"] == "micro")
        taken = set()
        for dependency in app["dependencies"]:
            piece = dependency["name"].partition("-")[0]
            if piece in sources:
                with self.subTest(dependency=dependency["name"]):
                    self.assertEqual(dependency["source"], sources[piece])
                taken.add(piece)
        self.assertEqual(taken, set(PIECES))

    def test_the_lockfile_resolves_only_clerkenwell_and_clapham_crates_from_their_tags(self):
        sources = piece_sources()
        packages = tomllib.loads((EXAMPLE / "Cargo.lock").read_text())["package"]
        for package in packages:
            with self.subTest(package=package["name"]):
                source = package.get("source", "")
                piece = package["name"].partition("-")[0]
                if piece in sources or source.startswith("git+"):
                    self.assertIn(piece, sources)
                    self.assertTrue(source.startswith(sources[piece] + "#"), source)
                elif not source:
                    self.assertEqual(package["name"], "micro")
                self.assertNotEqual(piece, "battersea")

    def test_the_workspace_builds_clerkenwell_without_a_patch(self):
        manifest = tomllib.loads((EXAMPLE / "Cargo.toml").read_text())
        self.assertNotIn("patch", manifest)

    def test_the_lockfile_takes_loro_and_generic_btree_from_crates_io(self):
        packages = tomllib.loads((EXAMPLE / "Cargo.lock").read_text())["package"]
        loro = [
            package for package in packages
            if package["name"] == "generic-btree" or package["name"].startswith("loro")
        ]
        self.assertIn("loro", {package["name"] for package in loro})
        for package in loro:
            with self.subTest(package=package["name"]):
                self.assertEqual(package.get("source"), "registry+https://github.com/rust-lang/crates.io-index")


if __name__ == "__main__":
    unittest.main()
