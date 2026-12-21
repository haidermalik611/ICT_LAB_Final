"""
Campus Computer Lab Help Desk — Backup Estimator (Task 3)
CS-117 Introduction to ICT | Open-Ended Lab

Formulas (from lab brief):
  - 1 GB = 1024 MB
  - Estimated time (seconds) = (total MB * 8) / speed (Mbps)

Own feature (developed on branch feature/backup-copies):
  - Supports multiple backup copies (e.g., 2 copies for redundancy)
  - Shows a Low-Space Warning when remaining free space is below 20%
"""

MB_PER_GB = 1024
LOW_SPACE_THRESHOLD_PERCENT = 20.0


def get_positive_int(prompt: str) -> int:
    """Keep asking until the user enters a whole number greater than 0."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number greater than 0.")
            continue
        if value <= 0:
            print("Value must be greater than 0. Zero and negative numbers are not allowed.")
            continue
        return value


def get_positive_float(prompt: str) -> float:
    """Keep asking until the user enters a decimal/number greater than 0."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input. Please enter a numeric value greater than 0.")
            continue
        if value <= 0:
            print("Value must be greater than 0. Zero and negative numbers are not allowed.")
            continue
        return value


def format_duration(seconds: float) -> str:
    """Format seconds into a human-friendly minutes/seconds string."""
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    minutes = int(seconds // 60)
    rem_seconds = seconds - (minutes * 60)
    if minutes < 60:
        return f"{seconds:.2f} seconds ({minutes} min {rem_seconds:.2f} sec)"
    hours = int(minutes // 60)
    rem_minutes = minutes % 60
    return f"{seconds:.2f} seconds ({hours} hr {rem_minutes} min {rem_seconds:.2f} sec)"


def main() -> None:
    print("=== Campus Computer Lab Backup Estimator ===")

    num_files = get_positive_int("Enter number of files to back up: ")

    single_copy_mb = 0.0
    for i in range(1, num_files + 1):
        size_mb = get_positive_float(f"  Enter size of file #{i} (MB): ")
        single_copy_mb += size_mb

    available_gb = get_positive_float("Enter available storage (GB): ")
    speed_mbps = get_positive_float("Enter network/transfer speed (Mbps): ")

    # --- Own Feature (branch: feature/backup-copies) ---
    backup_copies = get_positive_int("Enter number of backup copies (e.g., 1 or 2): ")
    total_mb = single_copy_mb * backup_copies
    # ---------------------------------------------------

    available_mb = available_gb * MB_PER_GB
    total_gb = total_mb / MB_PER_GB
    est_seconds = (total_mb * 8) / speed_mbps

    print("
--- Backup Summary ---")
    print(f"Files counted:         {num_files}")
    print(f"Single copy size:      {single_copy_mb:.2f} MB ({single_copy_mb / MB_PER_GB:.2f} GB)")
    print(f"Backup copies:         {backup_copies}")
    print(f"Total backup size:     {total_mb:.2f} MB ({total_gb:.2f} GB)")
    print(f"Available storage:     {available_mb:.2f} MB ({available_gb:.2f} GB)")
    print(f"Transfer speed:        {speed_mbps:.2f} Mbps")
    print(f"Estimated time:        {format_duration(est_seconds)}")

    if total_mb <= available_mb:
        remaining_mb = available_mb - total_mb
        remaining_pct = (remaining_mb / available_mb) * 100
        print(f"Storage check:         FITS! Remaining space: {remaining_mb:.2f} MB ({remaining_mb / MB_PER_GB:.2f} GB, {remaining_pct:.1f}% free)")
        if remaining_pct < LOW_SPACE_THRESHOLD_PERCENT:
            print("WARNING: Low space remaining after backup (less than 20% free). Consider freeing space or adding storage.")
    else:
        shortage_mb = total_mb - available_mb
        print(f"Storage check:         DOES NOT FIT. Short by {shortage_mb:.2f} MB ({shortage_mb / MB_PER_GB:.2f} GB).")


if __name__ == "__main__":
    main()
