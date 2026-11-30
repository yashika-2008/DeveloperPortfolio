import threading
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests  # type: ignore

# Local REST API Server
class MockAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        payload = {
            "id": 101,
            "developer": "Yashika",
            "github_username": "yashika-2008",
            "capstone": "Beginner Developer Ecosystem Portfolio",
            "skills": ["Linux", "Bash", "Git", "Python", "REST API"],
            "status": "Active"
        }
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def log_message(self, format, *args):
        pass

server = HTTPServer(("127.0.0.1", 8000), MockAPIHandler)
threading.Thread(target=server.serve_forever, daemon=True).start()

# Fetching Data from API Endpoint
url = "http://127.0.0"
print(f"Fetching data from {url} ...")
response = requests.get(url)
data = response.json()

with open("API/api_response.json", "w") as f:
    json.dump(data, f, indent=4)

print("API Data Successfully Saved to API/api_response.json!")
print(json.dumps(data, indent=4))
