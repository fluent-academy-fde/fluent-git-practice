import unittest

import app


class AppTest(unittest.TestCase):
    def setUp(self):
        self.rows = app.load()

    def test_title_shows_the_total(self):
        first = app.render(self.rows).splitlines()[0]
        self.assertEqual(first, "問い合わせ一覧（12件）")

    def test_only_the_chosen_channel_is_listed(self):
        lines = app.render(self.rows, "chat").splitlines()
        self.assertIn("ログインできない", "\n".join(lines))
        self.assertNotIn("請求書の宛名を変更したい", "\n".join(lines))
