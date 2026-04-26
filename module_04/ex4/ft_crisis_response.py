def crisis_handling(file_path: str) -> None:
    try:
        with open(file_path, 'r') as file:
            print(f"ROUTINE ACESS: Attempting accesS to '{file_path}'...")
            print(file.read())
            print("STATUS: Normal operations resumed\n")
    except PermissionError:
        print(f"CRISIS ALERT: Attempting access to '{file_path}'...")
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintaned\n")
        return
    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{file_path}'...")
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")
        return


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    files: list[str] = [
        "lost_archive.txt",
        "classified_data.txt",
        "standard_archive.txt",
        "ancient_fragment.txt",
        "corrupted_archive.txt"
    ]
    for file in files:
        crisis_handling(file)
    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
