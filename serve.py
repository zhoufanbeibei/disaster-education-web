"""Local preview with optional DashScope services. Run from the repository root."""
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


class Site(SimpleHTTPRequestHandler):
    def json_reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/avatar":
            self.json_reply(200, {"url": os.getenv("AVATAR_EMBED_URL", "")})
        else:
            super().do_GET()

    def do_POST(self):
        origin = self.headers.get("Origin", "")
        if self.headers.get("Host") != "127.0.0.1:8000" or (origin and urlsplit(origin).netloc != "127.0.0.1:8000"):
            return self.json_reply(403, {"error": "Local requests only"})
        key = {"/api/game": "DASHSCOPE_GAME_APP_ID", "/api/plan": "DASHSCOPE_PLAN_APP_ID"}.get(self.path)
        if not key:
            return self.json_reply(404, {"error": "Unknown route"})
        app, token = os.getenv(key), os.getenv("DASHSCOPE_API_KEY")
        if not app or not token:
            return self.json_reply(503, {"error": "请先配置 AI 服务环境变量"})
        size = int(self.headers.get("Content-Length", "0"))
        if not 0 < size <= 65536:
            return self.json_reply(413, {"error": "Invalid body size"})
        request = Request(f"https://dashscope.aliyuncs.com/api/v1/apps/{app}/completion",
                          data=self.rfile.read(size), headers={"Content-Type": "application/json",
                          "Authorization": f"Bearer {token}"})
        try:
            with urlopen(request, timeout=45) as response:
                self.json_reply(200, json.load(response))
        except (OSError, ValueError):
            self.json_reply(502, {"error": "AI 服务调用失败"})


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8000), Site).serve_forever()
