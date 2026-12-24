import os
from unittest.mock import patch

from django.test import SimpleTestCase
from PIL import Image

from . import batch


class FirefighterTests(SimpleTestCase):
    def test_home_footer(self):
        html = self.client.get("/firefighter/").content.decode()
        footer = html.split("<footer", 1)[1].split("</footer>", 1)[0]
        self.assertIn("2026 FIREdetect App", footer)
        self.assertNotIn("<a ", footer)
        self.assertNotIn("Developed", footer)
        self.assertIn("multiple", html)

    @patch.dict(os.environ, {"VISION_URL": ""})
    @patch("FIREFIGHTERAI.batch.requests.post")
    def test_embedded_ollama(self, post):
        post.return_value.json.return_value = {"message": {"content": '{"scene":"surface"}'}}
        note = batch.advise(Image.new("RGB", (16, 16)))
        self.assertEqual(post.call_args.args[0], "http://127.0.0.1:11434/api/chat")
        self.assertEqual(post.call_args.kwargs["json"]["messages"][0]["role"], "system")
        self.assertEqual(note, batch.GUIDES["surface"])
