import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_empty(self):
        self.assertRaises(ValueError, analyze, '{"streams":[]}')

    def test_rotate(self):
        self.assertEqual(analyze('{"streams":[{"codec_type":"video","width":8,"height":4,"tags":{"rotate":"90"}}]}')["width"], 4)

    def test_bad(self):
        self.assertRaises(ValueError, analyze, "[]")
