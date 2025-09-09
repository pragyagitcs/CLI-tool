import sys
from menu import display_menu
from dns_lookup import perform_dns_lookup
from subdomain_enum import enumerate_subdomains
from whois_lookup import perform_whois_lookup
from http_headers import check_http_headers

def main():
    while True:
        choice = display_menu()
        
        if choice == '1':
            domain = input("Enter the domain for DNS lookup: ")
            results = perform_dns_lookup(domain)
            print("DNS Lookup Results:")
            print(results)
        
        elif choice == '2':
            domain = input("Enter the domain for subdomain enumeration: ")
            subdomains = enumerate_subdomains(domain)
            print("Discovered Subdomains:")
            print("\n".join(subdomains))
        
        elif choice == '3':
            domain = input("Enter the domain for WHOIS lookup: ")
            whois_info = perform_whois_lookup(domain)
            print("WHOIS Information:")
            print(whois_info)
        
        elif choice == '4':
            domain = input("Enter the domain for HTTP header check: ")
            headers = check_http_headers(domain)
            print("HTTP Headers:")
            print(headers)
        
        elif choice == '5':
            print("Exiting the tool.")
            sys.exit(0)
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()