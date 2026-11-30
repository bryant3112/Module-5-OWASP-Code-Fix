import requests

allowed_urls = {
    "https://example.com/",
    "https://www.iana.org/"
}

url = input("Enter URL: ")

if url not in allowed_urls:
    print("Access denied: URL is not allowed.")

else:
    try:
        response = requests.get(
            url,
            timeout=5,
            allow_redirects=False
        )

        if response.status_code == 200:
            print(response.text)
        else:
            print("Request unccessful.")

    except requests.RequestException:
        print("Request failed.")            