from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class RepositoryConsistencyTests(unittest.TestCase):
    def test_root_and_packaged_frontend_are_identical(self):
        root_frontend = (ROOT / "index.html").read_bytes()
        packaged_frontend = (ROOT / "logic_calculator" / "static" / "index.html").read_bytes()
        self.assertEqual(root_frontend, packaged_frontend)


if __name__ == "__main__":
    unittest.main()
