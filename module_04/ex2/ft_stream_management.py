import sys


def stream_management() -> None:

    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    # 1. Read from stdin using input()
    archivist_id = input("Input Stream active. Enter archivist ID: ")
    status = input("Input Stream active. Enter status report: ")

    # 2. Write normal messages to stdout
    print(f"\n[STANDARD] Archive status from {archivist_id}: "
          f"{status}", file=sys.stdout)

    # 3. Write alerts to stderr
    print(
        "[ALERT] System diagnostic: Communication channels verified",
        file=sys.stderr
    )

    print("[STANDARD] Data transmission complete\n")
    print("Three-channel communication test successful.")


if __name__ == "__main__":
    stream_management()
