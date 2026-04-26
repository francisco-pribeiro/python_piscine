def modern_text() -> None:
    file_path: str = "new_discovery.txt"

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    print(f"Accessing Storage Vault: {file_path}")

    try:
        with open(file_path, 'w') as file:
            print(f"Initializing new storage unit: {file_path}...\n")
            print("Storage unit created successfully...")

            print("\nInscribing preservation data...")
            file.write("[ENTRY 001] New quantum algorithm discovered\n")
            file.write("[ENTRY 002] Efficiency increased by 347%\n")
            file.write("[ENTRY 003] Archived by Data Archivist trainee")
    except PermissionError:
        print("ERROR: Storage vault Cannot be accessed. "
              "Check your permissions.")
        return
    except IsADirectoryError:
        print(f"ERROR: {file_path} is a directory.")
        return
    except OSError:
        print("ERROR: Disk has no space. "
              "Delete your selfies.")
        return

    print("\nData inscription complete. Storage unit sealed")
    print(f"Archive {file_path} ready for long-term preservation.")


if __name__ == "__main__":
    modern_text()
