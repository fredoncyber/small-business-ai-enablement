import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_workshop import build, FILES
from check_version import check

class TestRelease(unittest.TestCase):
    def test_version(self):
        check()

    def test_reproducible_allowlisted_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp)/"a.zip", Path(temp)/"b.zip"
            self.assertEqual(build(a), build(b))
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with ZipFile(a) as archive:
                self.assertEqual(tuple(archive.namelist()), FILES)
                self.assertIsNone(archive.testzip())
                for name in FILES:
                    self.assertEqual(archive.read(name), (ROOT/name).read_bytes())
            digest = hashlib.sha256(a.read_bytes()).hexdigest()
            self.assertEqual(a.with_suffix(".zip.sha256").read_text().split()[0], digest)
