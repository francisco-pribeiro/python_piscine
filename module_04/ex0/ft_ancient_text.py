def display_ancient_text() -> None:
    file_name: str = "ancient_fragment.txt"

    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print(f"Accessing Storage Vault: {file_name}")

    try:
        with open(file_name, 'r') as file:
            print("Connection established...\n")
            print("RECOVERED DATA")
            print(file.read())
    except FileNotFoundError:
        print("ERROR: Storage vault not found. "
              "Run data generator first.")
        return

    print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    display_ancient_text()
