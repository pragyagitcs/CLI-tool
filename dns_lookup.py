def perform_dns_lookup(domain):
    import socket

    try:
        ip_address = socket.gethostbyname(domain)
        return {
            'domain': domain,
            'ip_address': ip_address
        }
    except socket.gaierror as e:
        return {
            'domain': domain,
            'error': str(e)
        }