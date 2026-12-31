import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class FileTreeTest(unittest.TestCase):
    def test_mirrored_project_path_keeps_both_files(self):
        script = Path(__file__).resolve().with_name("ultimate-tree-gen.py")
        with TemporaryDirectory() as tmp:
            project = Path(tmp).resolve() / "project"
            # Mirror the absolute path inside the project, as in a backup.
            parts = project.parts[1:]
            mirror = project.joinpath(*parts)
            mirror.mkdir(parents=True)
            (project / "report.txt").touch()
            (mirror / "report.txt").touch()

            subprocess.run(
                [sys.executable, "-I", "-B", str(script), "project"],
                cwd=tmp, check=True, stdout=subprocess.PIPE,
            )
            tree = (Path(tmp) / "file-tree_project.md").read_text(encoding="utf-8")
            lines = [line.rstrip() for line in tree.splitlines()]
            self.assertIn("└── report.txt", lines)
            self.assertIn("│   " * len(parts) + "└── report.txt", lines)


if __name__ == "__main__":
    unittest.main()
