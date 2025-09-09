def check_http_headers(domain):
    import requests

    try:
        response = requests.get(f"http://{domain}", timeout=5)
        headers = response.headers
        organized_headers = {key: value for key, value in headers.items()}
        return organized_headers
    except requests.RequestException as e:
        return {"error": str(e)}