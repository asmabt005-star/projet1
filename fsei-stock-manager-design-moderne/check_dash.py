import urllib.request, urllib.error
try:
r = urllib.request.urlopen("http://127.0.0.1:8001/dashboard")
print("STATUS:", r.status)
except urllib.error.HTTPError as e:
print("HTTP_ERROR:", e.code)
print(e.read().decode("utf-8", errors="replace")[:1500])
