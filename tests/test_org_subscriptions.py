import unittest
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.values = []
    def handle_starttag(self, tag, attrs):
        self.values += [v for k, v in attrs if k in ('src', 'href', 'value') and v]
class ORGSubscriptions(unittest.TestCase):
    def test_assets_use_page_base(self):
        text = (ROOT / 'theme/footer.html').read_text()
        self.assertIn('{{base}}theme/subscriptions.css', text)
        self.assertIn('{{base}}theme/subscriptions.js', text)
        self.assertIn('<dialog', text)
    def test_no_private_endpoint(self):
        text = ''.join(p.read_text() for p in (ROOT / 'theme').glob('subscriptions.*'))
        text += (ROOT / 'theme/footer.html').read_text()
        self.assertNotIn('/private-', text)
        self.assertNotIn('a0027fd9512233d3164f5e10e98678b1d5b0596d946fbd0eee332125e76f9fec', text)
    def test_google_ics_endpoints_public(self):
        parser = Links(); parser.feed((ROOT / 'theme/footer.html').read_text())
        urls = [u for u in parser.values if '/calendar/ical/' in u]
        self.assertTrue(urls)
        self.assertTrue(all('/public/basic.ics' in u for u in urls))
    def test_shared_room_links_removed(self):
        for f in ['events/2026/2026-12-18-simple-presence-qigong.md', 'events/drafts/2026-12-18-simple-presence-silent-meditation.md']:
            self.assertNotIn('join_url:', (ROOT / f).read_text())
    def test_fots_and_registration(self):
        self.assertIn('BYDAY=-1FR', (ROOT / 'events/2027/2027-01-29-fellowship-of-the-spirit-fots.md').read_text())
        self.assertIn('https://www.zeffy.com/en-US/ticketing/weekly-assembly', (ROOT / 'events/2026/2026-12-23-weekly-assembly-with-entheo-community.md').read_text())
    def test_silent_not_active(self):
        self.assertFalse((ROOT / 'events/2026/2026-12-18-simple-presence-silent-meditation.md').exists())
