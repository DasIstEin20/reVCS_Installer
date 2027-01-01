"""Offline checks for the checked-in Pages output. Requires only Python 3."""
from html.parser import HTMLParser
import json
from pathlib import Path
import struct
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from localize_site import LANGUAGE_PATHS, LocalizedPage, ROOT, SITE, URL

PROJECT = '5toqN-IyHSU iG8VuPN4ooM 2K-Y32fjh0g OxcL9JMnOKU 7A0bkP0os_w fprE8-MXTbM FTR0Kt9196M 5DyMZ7SNvMU'.split()
COMMUNITY = 'tb1hGoocSwE nXkRqisRArA oaIGzZBH5DI 2bdV_rvTumc 5qLGVr2p6zw a0kr1Ph5gm0'.split()


class Markup(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def find(self, tag, attribute):
        return [a[attribute] for t, a in self.tags if t == tag and attribute in a]


class Pages(unittest.TestCase):
    def test_languages(self):
        main = (SITE / "index.html").read_text(encoding="utf-8")
        expected = set(LANGUAGE_PATHS)
        locations = {URL + path for path in LANGUAGE_PATHS.values()}
        tree = ET.parse(SITE / "sitemap.xml")
        self.assertEqual(locations, {loc.text for loc in tree.findall(".//{*}loc")})
        for language, folder in LANGUAGE_PATHS.items():
            with self.subTest(language=language):
                path = SITE / folder / "index.html"
                if language != "en":
                    parser = LocalizedPage(language)
                    parser.feed(main)
                    parser.close()
                    self.assertEqual("".join(parser.output), path.read_text(encoding="utf-8"))
                doc = Markup(path)
                self.assertEqual(doc.find("html", "lang"), [language])
                self.assertEqual(set(doc.find("a", "data-locale")), expected)
                self.assertEqual(set(doc.find("link", "hreflang")), expected | {"x-default"})
                active = [a["data-locale"] for tag, a in doc.tags
                          if "data-locale" in a and a.get("aria-current") == "page"]
                self.assertEqual([language], active)
                self.assertEqual([URL + folder], [a["href"] for t, a in doc.tags
                                 if t == "link" and a.get("rel") == "canonical"])
                ids = [a["id"] for _, a in doc.tags if "id" in a]
                self.assertEqual(len(ids), len(set(ids)))
                for _, params in doc.tags:
                    for key in ("href", "src", "data-mp4", "data-webm", "data-src", "poster"):
                        if not params.get(key):
                            continue
                        value = urlsplit(params[key])
                        if value.scheme or value.netloc:
                            self.assertEqual(value.scheme, "https")
                        elif value.path:
                            target = (path.parent / unquote(value.path)).resolve()
                            self.assertTrue(target.is_relative_to(SITE))
                            self.assertTrue(target.is_file(), str(target))
                        elif value.fragment:
                            self.assertIn(value.fragment, ids)

    def test_media_and_fallbacks(self):
        capture = SITE / "assets/setup-preview.png"
        self.assertEqual(struct.unpack(">II", capture.read_bytes()[16:24]), (1414, 943))
        for folder in LANGUAGE_PATHS.values():
            with self.subTest(folder=folder):
                doc = Markup(SITE / folder / "index.html")
                videos = [a for t, a in doc.tags if t == "a" and "data-video-id" in a]
                self.assertEqual([a["data-video-id"] for a in videos], PROJECT + COMMUNITY)
                self.assertFalse(any(t == "iframe" for t, _ in doc.tags))
                sources = doc.find("img", "src")
                for video in videos:
                    code = video["data-video-id"]
                    self.assertEqual(video["href"], "https://www.youtube.com/watch?v=" + code)
                    self.assertEqual(sum(Path(src).stem == code and Path(src).parent.name == "videos"
                                         and Path(src).suffix in {".jpg", ".webp"} for src in sources), 1)
                self.assertEqual(sum(src.endswith("assets/logo.webp") for src in sources), 3)
                for name, count in (("scene", 3), ("photo", 15)):
                    self.assertEqual(sum(name in a.get("class", "").split() for _, a in doc.tags), count)
                self.assertEqual(len(doc.find("video", "data-mp4")), 1)
                self.assertEqual(len(doc.find("video", "data-webm")), 1)
                self.assertIn("#community-showcases", doc.find("a", "href"))

    def test_release_links(self):
        release = json.loads((SITE / "release.json").read_text(encoding="utf-8"))
        feed = ET.parse(ROOT / "manifests/version.xml")
        self.assertEqual(release["game_version"], feed.find("game").get("version"))
        self.assertEqual(release["version"], feed.find("installer").get("version"))
        files = release["downloads"]
        checksums = {}
        for file in (ROOT / "releases").glob("SHA256SUMS-*.txt"):
            for line in file.read_text(encoding="utf-8-sig").splitlines():
                parts = line.split(maxsplit=1)
                if len(parts) == 2 and parts[1] in files:
                    checksums[parts[1]] = parts[0]
        download_fields = ('lightweight_installer_file', 'full_installer_file',
                           'offline_manager_update_file', 'offline_update_file',
                           'manager_update_file', 'tools_file', 'game_update_file')
        self.assertEqual(set(files), {release[key] for key in download_fields})
        for folder in LANGUAGE_PATHS.values():
            links = Markup(SITE / folder / "index.html").find("a", "href")
            for name, entry in files.items():
                self.assertIn(entry["url"], links)
                self.assertEqual(checksums[name], entry["sha256"])
                self.assertTrue(entry["url"].endswith("/" + name))
        for update in feed.findall("./game/updates/update"):
            if update.get("to") == release["game_version"]:
                row = files[update.get("file")]
                self.assertEqual(row["sha256"], update.get("sha256"))
                self.assertEqual(row["bytes"], int(update.get("bytes")))
                self.assertEqual(row["url"], update.find("source").get("url"))


if __name__ == "__main__":
    unittest.main()
