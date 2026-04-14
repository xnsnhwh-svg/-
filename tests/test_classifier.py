import unittest
import os
import sys

# Ensure skill can be imported
sys.path.append(os.path.join(os.path.dirname(__file__), '../skills/msg-classifier'))
from classifier import classify_message

class TestClassifier(unittest.TestCase):
    def test_basic_classification(self):
        msg = {
            "content": "C8 挑战已提交.zip",
            "type": "file",
            "sender": {"nickname": "张三"}
        }
        result = classify_message(msg)
        self.assertEqual(result['intent'], 'submission')
        self.assertEqual(result['challenge_ref'], 'C8')

if __name__ == '__main__':
    unittest.main()
