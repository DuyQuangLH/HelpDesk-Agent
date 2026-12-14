import unittest
from agent import run


class StopConditionsTest(unittest.TestCase):
    def setUp(self):
        from unittest.mock import patch
        from schema import Intent, IntentClassification
        self.classifier = patch("agent.classify_with_llm", return_value=
                                IntentClassification(intent=Intent.TRACK_ORDER, order_id="AN1001", phone=None))
        self.mock_classify = self.classifier.start()
        self.addCleanup(self.classifier.stop)

    def test_answer_with_one_step(self):
        self.assertIn("DONE sau 1 bước", run("Đơn AN1001 ở đâu?", max_steps=1))

    def test_repeat_detection(self):
        def timeout(order_id):
            raise TimeoutError("shipping API timeout")
        self.assertIn("phát hiện lặp", run("Đơn AN1001 ở đâu?", max_steps=8,
                                              max_repeats=2, order_tool=timeout))
        self.assertEqual(self.mock_classify.call_count, 3)

    def test_budget_exhaustion(self):
        def timeout(order_id):
            raise TimeoutError("shipping API timeout")
        self.assertIn("hết ngân sách 1 bước", run("Đơn AN1001 ở đâu?", max_steps=1,
                                                   order_tool=timeout))


if __name__ == "__main__":
    unittest.main()

class LlmClassificationTest(unittest.TestCase):
    def test_missing_key(self):
        from unittest.mock import patch
        from llm import classify_with_llm
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "HCMUS_API_KEY"):
                classify_with_llm("Đơn AN1001?")

    def test_uses_api_response_and_validates_schema(self):
        import io
        from unittest.mock import patch
        from llm import classify_with_llm

        class Response:
            def __enter__(self):
                return io.BytesIO(b'{"choices":[{"message":{"content":"{\\"intent\\":\\"track_order\\",\\"order_id\\":\\"AN1001\\",\\"phone\\":null}"}}]}')
            def __exit__(self, *args):
                return False

        with patch.dict("os.environ", {"HCMUS_API_KEY": "sk-test-key"}):
            with patch("llm.urlopen", return_value=Response()) as send:
                result = classify_with_llm("Đơn AN1001?")
        self.assertEqual(result.order_id, "AN1001")
        request = send.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer sk-test-key")




    def test_forbidden_explains_next_step(self):
        from urllib.error import HTTPError
        from unittest.mock import patch
        from llm import classify_with_llm
        error = HTTPError("https://api-fit.hcmus.edu.vn/v1/chat/completions", 403,
                          "Forbidden", {}, None)
        with patch.dict("os.environ", {"HCMUS_API_KEY": "sk-test-key"}):
            with patch("llm.urlopen", side_effect=error):
                with self.assertRaisesRegex(RuntimeError, "403 Forbidden"):
                    classify_with_llm("Đơn AN1001?")

if __name__ == "__main__":
    unittest.main()



