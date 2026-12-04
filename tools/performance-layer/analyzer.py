
import argparse
import csv
import statistics
from pathlib import Path


def analyze_log(filename):
    path = Path(filename)

    if not path.is_file():
        print(f"Error: File not found: {path}")
        return

    frame_times = []

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or "frame_time_ms" not in reader.fieldnames:
            print("Error: CSV needs a frame_time_ms column.")
            return

        for row in reader:
            try:
                value = float(row["frame_time_ms"])
                if value > 0:
                    frame_times.append(value)
            except (ValueError, TypeError):
                continue

    if not frame_times:
        print("No valid frame measurements found.")
        return

    average = statistics.mean(frame_times)
    sorted_times = sorted(frame_times)
    p95 = sorted_times[int((len(sorted_times) - 1) * 0.95)]

    print("\n=== EmuFive Performance Layer ===")
    print(f"Frames analyzed: {len(frame_times)}")
    print(f"Average frame time: {average:.2f} ms")
    print(f"Average FPS: {1000 / average:.2f}")
    print(f"95th percentile frame time: {p95:.2f} ms")
    print(f"Slow frames (>33.33 ms): "
          f"{sum(t > 33.33 for t in frame_times)}")
    print(f"Very slow frames (>50 ms): "
          f"{sum(t > 50 for t in frame_times)}")

    print("\nNote: Frame-time data alone cannot identify")
    print("whether the CPU or GPU is the bottleneck.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Analyze EmuFive frame-time measurements."
    )
    parser.add_argument("csv_file", help="CSV file containing frame_time_ms")
    args = parser.parse_args()

    analyze_log(args.csv_file)
              
