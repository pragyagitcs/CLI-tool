def enumerate_subdomains(domain):
    import subprocess

    # Using a simple subdomain enumeration tool (like sublist3r or dnsenum)
    try:
        result = subprocess.run(['sublist3r', '-d', domain], capture_output=True, text=True)
        subdomains = result.stdout.splitlines()
        return subdomains
    except Exception as e:
        print(f"An error occurred while enumerating subdomains: {e}")
        return []