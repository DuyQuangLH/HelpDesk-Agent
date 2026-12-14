import unittest
from agent import run


class StopConditionsTest(unittest.TestCase):
    def test_answer_with_one_step(self):
        self.assertIn("DONE sau 1 bước", run("Đơn AN1001 ở đâu?", max_steps=1))

    def test_repeat_detection(self):
        def timeout(order_id):
            raise TimeoutError("shipping API timeout")
        self.assertIn("phát hiện lặp", run("Đơn AN1001 ở đâu?", max_steps=8,
                                              max_repeats=2, order_tool=timeout))

    def test_budget_exhaustion(self):
        def timeout(order_id):
            raise TimeoutError("shipping API timeout")
        self.assertIn("hết ngân sách 1 bước", run("Đơn AN1001 ở đâu?", max_steps=1,
                                                   order_tool=timeout))


if __name__ == "__main__":
    unittest.main()

