def display_menu():
    print("Welcome to the Recon CLI Tool")
    print("Please select a reconnaissance task:")
    print("1. DNS Lookup")
    print("2. Subdomain Enumeration")
    print("3. WHOIS Lookup")
    print("4. HTTP Header Check")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")
    return choice