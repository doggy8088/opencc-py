from pathlib import Path
import unittest
from opencc_py import converter


class TaiwanQualityTests(unittest.TestCase):
    def test_quality_and_idempotence_on_every_route(self):
        routes = {}
        text = Path(__file__).with_name('taiwan-quality.tsv').read_text(encoding='utf-8')
        for line in text.splitlines():
            route, source, expected = line.split('\t')
            if route not in routes:
                routes[route] = converter('cn', route)
            convert = routes[route]
            with self.subTest(route=route, source=source):
                self.assertEqual(convert(source), expected)
                self.assertEqual(convert(expected), expected)
                if route in ('tw2', 'twp', 'tw2g'):
                    self.assertNotIn('賬', expected)
                    self.assertNotIn('羣', expected)
        self.assertEqual(set(routes), {'t', 'tw', 'hk', 'tw2', 'twp', 'tw2g'})

    def test_other_sources_leave_no_simplified_characters(self):
        for source_locale, target_locale, text, expected in (
            ('tw2', 't', '開發者的開發環境與競品', '開發者的開發環境與競品'),
            ('tw2', 'hk', '開發者的開發環境與競品', '開發者的開發環境與競品'),
            ('twp', 't', '類別範本', '類模板'),
            ('jp', 't', '侠と蝉、反乱を放棄、遥かな猪', '俠と蟬、叛亂を拋棄、遙かな豬'),
        ):
            with self.subTest(source=source_locale, target=target_locale):
                self.assertEqual(converter(source_locale, target_locale)(text), expected)
