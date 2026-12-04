import subprocess
import sys
import unittest
from pathlib import Path

FOLDER = Path(__file__).parent
ANALYZER = FOLDER / "analyzer.py"
SAMPLE = FOLDER / "sample_frame_times.csv"


class PerformanceAnalyzerTests(unittest.TestCase):

    def test_sample_csv_results(self):
            def test_missing_file(self):
        missing_file = FOLDER / "this_file_does_not_exist.csv"

        result = subprocess.run(
            [sys.executable, str(ANALYZER), str(missing_file)],
            capture_output=True,
            text=True
        )

        self.assertIn("Error: File not found:", result.stdout)
        result = subprocess.run(
            [sys.executable, str(ANALYZER), str(SAMPLE)],
            capture_output=True,
            text=True,
            check=True
        )

        output = result.stdout

        expected_results = [
            "Frames analyzed: 7",
            "Average frame time: 25.50 ms",
            "Average FPS: 39.22",
            "95th percentile frame time: 33.50 ms",
            "Slow frames (>33.33 ms): 2",
            "Very slow frames (>50 ms): 0",
        ]

        for expected in expected_results:
            with self.subTest(result=expected):
                self.assertIn(expected, output)


if __name__ == "__main__":
    unittest.main()
