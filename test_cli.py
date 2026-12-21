import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-meminfo.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        self.check([], 'MemTotal: 2048 kB  \nMemAvailable: 1024 kB\t\nSwapTotal: 0 kB\nSwapFree: 0 kB ',
                   'RAM: 1.0 MiB available of 2.0 MiB\nSwap: 0.0 MiB available of 0.0 MiB')

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, *[]], input='MemTotal: 1024 kB\nMemAvailable: 512 kB\n',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        self.check([], 'Other: ? kB\nMemTotal: 1024 kB\nMemAvailable: 512 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB', 'RAM: 0.5 MiB available of 1.0 MiB\nSwap: 0.0 MiB available of 0.0 MiB')

    def test_json_lines(self):
        args = ['--jsonl']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='MemTotal: 111 kB\nMemAvailable: 11 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'type': 'RAM', 'total_kib': 111, 'available_kib': 11},
         {'type': 'Swap', 'total_kib': 0, 'available_kib': 0}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check([], 'MemTotal: 2048 kB\nMemAvailable: 512 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB', 'RAM: 0.5 MiB available of 2.0 MiB\nSwap: 0.0 MiB available of 0.0 MiB')
        self.check([], '', None)

if __name__ == '__main__':
    unittest.main()
