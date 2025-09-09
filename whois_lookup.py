def perform_whois_lookup(domain):
    import whois

    try:
        w = whois.whois(domain)
        return {
            "Domain Name": w.domain,
            "Registrar": w.registrar,
            "Whois Server": w.whois_server,
            "Creation Date": w.creation_date,
            "Expiration Date": w.expiration_date,
            "Updated Date": w.updated_date,
            "Name Servers": w.name_servers,
            "Status": w.status,
        }
    except Exception as e:
        return {"Error": str(e)}