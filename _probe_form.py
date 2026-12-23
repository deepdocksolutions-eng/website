import urllib.parse
import urllib.request

data = urllib.parse.urlencode({
    "entry.1052419966": "Cursor integration test",
    "entry.182647135": "test@deepdocksolutions.com",
    "entry.1154193437": "Deepdock test",
    "entry.1155003752": "Danaos",
    "entry.1048334524": "Please delete this row. It only checks that the website form reaches the Google Form.",
}).encode()
url = "https://docs.google.com/forms/d/e/1FAIpQLSdaziih7eF6nak-rCwyDibJxM1UfnklV--cP1TljhELcANcxA/formResponse"
req = urllib.request.Request(url, data=data, method="POST")
try:
    with urllib.request.urlopen(req, timeout=30) as res:
        body = res.read().decode("utf-8", "replace")
        print("status", res.status)
        print("final", res.geturl())
        print("recorded", "response has been recorded" in body.lower() or "Your response has been recorded" in body)
        print(body[body.find("<title>"):body.find("</title>")+8] if "<title>" in body else body[:400])
except Exception as exc:
    print(type(exc).__name__, exc)
    if hasattr(exc, "code"):
        print("code", exc.code)
        err = exc.read().decode("utf-8", "replace")
        print(err[:800])
