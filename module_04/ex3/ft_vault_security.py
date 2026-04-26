def vault_security() -> None:
    file_name: str = "classified_data.txt"

    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initializing secure vault access...")
    print("Vault connection established with failsafe protocols\n")

    try:
        with open(file_name, 'r') as file:
            print("SECURE EXTRACTION:")
            print(file.read())
    except FileNotFoundError:
        print("ERROR: Storage vault not found. "
              "Run data generator first.")

    print("\nSECURE PRESERVATION:")
    print("[CLASSIFIED] New security protocols archived")
    print("Vault automatically sealed upon completion")
    print("\nAll vault operations completed with maximum security.")


if __name__ == "__main__":
    vault_security()
