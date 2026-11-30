import unittest
from unittest import mock
from vstenv import wine, download

class WineSourcesTest(unittest.TestCase):
    def test_one_fixed_source_no_lookup(self):
        with mock.patch.object(download, "text", side_effect=AssertionError("no network lookup")):
            srcs = wine.wine_tarball_sources()
        self.assertEqual([u for u, _ in srcs], [wine.WINE_BUILD["url"]])
        self.assertIn(wine.WINE_BUILD["tag"], srcs[0][1])
    def test_pin_is_a_versioned_upstream_url_with_sha256(self):
        b = wine.WINE_BUILD
        self.assertIn(f"/download/{b['tag']}/", b["url"])
        self.assertRegex(b["sha256"], r"^[0-9a-f]{64}$")
    def test_provision_passes_the_pin_to_fetch(self):
        import tempfile
        from pathlib import Path
        seen = {}
        def fake(url, dest, **kw): seen.update(url=url, **kw); raise RuntimeError("stop")
        with tempfile.TemporaryDirectory() as d, mock.patch.object(wine.paths, "WINE_DIR", Path(d) / "w"), \
             mock.patch.object(wine.paths, "DOWNLOADS", Path(d) / "dl"), mock.patch.object(wine.paths, "ensure_dirs"), \
             mock.patch.object(download, "fetch", fake):
            with self.assertRaises(RuntimeError): wine.provision()
        self.assertEqual((seen["url"], seen["sha256"]), (wine.WINE_BUILD["url"], wine.WINE_BUILD["sha256"]))

if __name__ == "__main__": unittest.main()
