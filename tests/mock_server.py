"""本地模拟极光 AI 接口，只用于测试 scripts/jiguang.py，不会访问真实服务。"""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

PNG_BYTES = (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00"
             b"\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\xff\xff?\x00\x05\xfe\x02\xfe\xa7\x9a\xa0\x8b"
             b"\x00\x00\x00\x00IEND\xaeB`\x82")

MODELS = [
    {
        "id": "test-image", "object": "model", "name": "测试图片模型", "description": "支持参考图",
        "type": "image",
        "input": {"prompt": {"required": True, "max_bytes": 2000},
                  "images": {"max_count": 2, "required": False}, "videos": {"max_count": 0, "required": False}},
        "parameters": [
            {"name": "aspect_ratio", "label": "比例", "type": "select", "required": True, "default": "1:1",
             "options": [{"value": "1:1"}, {"value": "3:4"}, {"value": "9:16"}]},
            {"name": "resolution", "label": "分辨率", "type": "select", "required": True, "default": "1K",
             "options": [{"value": "1K"}, {"value": "2K"}, {"value": "4K"}]},
        ],
        "fixed_parameters": {"output_count": 1},
        "pricing": {"unit": "credits", "rules": [
            {"when": {"resolution": "1K"}, "credits": 0.06},
            {"when": {"resolution": "4K"}, "credits": 0.12},
        ]},
    },
    {
        "id": "test-multi", "object": "model", "name": "按张计费模型", "type": "image",
        "input": {"prompt": {"required": True, "max_bytes": 2000},
                  "images": {"max_count": 4, "required": False}, "videos": {"max_count": 0, "required": False}},
        "parameters": [
            {"name": "output_count", "label": "数量", "type": "number", "required": True, "default": 1,
             "min": 1, "max": 4, "integer": True},
        ],
        "fixed_parameters": {},
        "pricing": {"unit": "credits", "rules": [{"when": {}, "credits": 0.2}],
                    "multiplier": {"parameter": "output_count"}},
    },
    {
        "id": "test-fixed-video", "object": "model", "name": "固定 8 秒视频模型", "type": "video",
        "input": {"prompt": {"required": True, "max_bytes": 5000},
                  "images": {"max_count": 3, "required": False}, "videos": {"max_count": 0, "required": False}},
        "parameters": [
            {"name": "aspect_ratio", "label": "比例", "type": "select", "required": True, "default": "9:16",
             "options": [{"value": "9:16"}]},
        ],
        "fixed_parameters": {"duration": 8},
        "pricing": {"unit": "credits", "rules": [{"when": {}, "credits": 2.5}]},
    },
    {
        "id": "test-omni", "object": "model", "name": "带模式的视频模型", "type": "video",
        "input": {"prompt": {"required": True, "max_bytes": 5000},
                  "images": {"max_count": 7, "required": False}, "videos": {"max_count": 0, "required": False},
                  "modes": {"first-frame": {"images": {"max_count": 1, "min_count": 1, "required": True}},
                            "reference": {"images": {"max_count": 7, "min_count": 0, "required": False}},
                            "text-to-video": {"images": {"max_count": 0, "min_count": 0, "required": False}}}},
        "parameters": [
            {"name": "mode", "label": "模式", "type": "select", "required": True, "default": "reference",
             "options": [{"value": "text-to-video"}, {"value": "first-frame"}, {"value": "reference"}]},
        ],
        "fixed_parameters": {},
        "pricing": {"unit": "credits", "rules": [{"when": {}, "credits": 1.4}]},
    },
    {
        "id": "test-video", "object": "model", "name": "测试视频模型", "type": "video",
        "input": {"prompt": {"required": True, "max_bytes": 5000},
                  "images": {"max_count": 3, "required": False},
                  "videos": {"max_count": 1, "required": False, "requires_duration_seconds": True,
                             "max_duration_seconds": 10}},
        "parameters": [
            {"name": "duration", "label": "时长", "type": "select", "required": True, "default": 5,
             "options": [{"value": 5}, {"value": 10}]},
            {"name": "aspect_ratio", "label": "比例", "type": "select", "required": True, "default": "9:16",
             "options": [{"value": "9:16"}, {"value": "16:9"}]},
        ],
        "fixed_parameters": {},
        "parameter_constraints": {"allowed_combinations": [
            {"duration": 5, "aspect_ratio": "9:16"}, {"duration": 10, "aspect_ratio": "9:16"},
            {"duration": 5, "aspect_ratio": "16:9"},
        ]},
        "pricing": {"unit": "credits", "rules": [
            {"when": {"duration": 5}, "credits": 2},
            {"when": {"duration": 10}, "credits": 4},
        ], "reference_video": {"credits_per_second": 0.5, "credits_per_task": 1}},
    },
]


class State:
    def __init__(self):
        self.lock = threading.Lock()
        self.requests = []          # (method, path, headers, body)
        self.generations = {}
        self.idempotency = {}
        self.uploads = {}
        self.put_files = {}
        self.breakdowns = {}
        self.plans = {}
        self.boards = {}
        self.fail_next = []         # 依次弹出的 (status, code, retry_after)
        self.polls_before_done = 1
        self.task_outcome = "succeeded"
        self.counter = 0
        self.canvas_always_conflict = False
        self.redirect_models = False

    def next_id(self, prefix):
        self.counter += 1
        return "%s%012d" % (prefix, self.counter)


def make_handler(state, base):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _read(self):
            length = int(self.headers.get("Content-Length") or 0)
            return self.rfile.read(length) if length else b""

        def _send(self, status, payload, headers=None):
            raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            for k, v in (headers or {}).items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(raw)

        def _ok(self, data, status=200):
            self._send(status, {"data": data, "request_id": "req_test"})

        def _err(self, status, code, message, headers=None):
            self._send(status, {"error": {"code": code, "message": message}, "request_id": "req_test"}, headers)

        def _handle(self, method):
            url = urlparse(self.path)
            path = url.path
            raw = self._read()
            body = None
            if raw and path.startswith("/api/v1"):
                try:
                    body = json.loads(raw.decode("utf-8"))
                except ValueError:
                    body = None
            with state.lock:
                state.requests.append((method, path, dict(self.headers), body if body is not None else raw))
            # 文件直传与下载
            if path.startswith("/put/") and method == "PUT":
                state.put_files[path] = raw
                self.send_response(200)
                self.end_headers()
                return
            if path.startswith("/files/"):
                data = b"VIDEO" if path.endswith(".mp4") else PNG_BYTES
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            if self.headers.get("Authorization") != "Bearer test-key":
                return self._err(401, "invalid_api_key", "bad key")
            if state.fail_next and method == "POST":
                status, code, retry_after = state.fail_next.pop(0)
                headers = {"Retry-After": str(retry_after)} if retry_after is not None else None
                return self._err(status, code, "simulated", headers)
            api = path[len("/api/v1"):]
            if api == "/models" and method == "GET" and state.redirect_models:
                self.send_response(302)
                self.send_header("Location", base() + "/files/leak.png")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            if api == "/models" and method == "GET":
                return self._ok({"object": "list", "data": MODELS, "has_more": False})
            if api == "/uploads" and method == "POST":
                asset_id = state.next_id("asset_")
                state.uploads[asset_id] = body
                return self._ok({"id": asset_id, "object": "asset", "kind": "image", "mime_type": body["mime_type"],
                                 "size_bytes": body["size_bytes"], "status": "pending",
                                 "upload": {"method": "PUT", "url": base() + "/put/" + asset_id,
                                            "headers": {"Content-Type": body["mime_type"], "X-Test": "1"},
                                            "expires_at": "2099-01-01T00:00:00Z"}})
            if api == "/generations" and method == "POST":
                key = self.headers.get("Idempotency-Key")
                if key and key in state.idempotency:
                    old_body, gen_id = state.idempotency[key]
                    if old_body != body:
                        return self._err(409, "idempotency_conflict", "conflict")
                    data = dict(state.generations[gen_id])
                    data["idempotent_replay"] = True
                    return self._ok(data, 202)
                model = next((m for m in MODELS if m["id"] == body.get("model")), None)
                if not model:
                    return self._err(400, "invalid_parameters", "unknown model")
                gen_id = state.next_id("gen_")
                task = {"id": gen_id, "object": "generation", "model": model["id"], "type": model["type"],
                        "status": "queued", "progress": 0, "credits": 1, "output": {"assets": []},
                        "error": None, "polls": 0, "request": body}
                state.generations[gen_id] = task
                if key:
                    state.idempotency[key] = (body, gen_id)
                return self._ok(self._public(task), 202)
            if api.startswith("/generations/") and method == "GET":
                task = state.generations.get(api.split("/")[-1])
                if not task:
                    return self._err(404, "not_found", "no task")
                task["polls"] += 1
                if task["polls"] >= state.polls_before_done and task["status"] not in ("succeeded", "failed"):
                    task["status"] = state.task_outcome
                    if state.task_outcome == "succeeded":
                        ext = ".mp4" if task["type"] == "video" else ".png"
                        task["output"]["assets"] = [{"type": task["type"], "url": base() + "/files/" + task["id"] + ext,
                                                     "width": 1024, "height": 1024}]
                        task["progress"] = 100
                    else:
                        task["error"] = {"code": "content_rejected", "message": "内容审核未通过"}
                elif task["status"] == "queued":
                    task["status"] = "processing"
                return self._ok(self._public(task))
            if api == "/generations" and method == "GET":
                rows = [self._public(t) for t in state.generations.values()]
                return self._ok({"object": "list", "data": rows, "has_more": False})
            if api == "/breakdowns" and method == "POST":
                brk = state.next_id("brk_").replace("brk_0", "brk_1")
                state.breakdowns[brk] = {"id": brk, "object": "breakdown", "status": "processing", "stage": "analyzing",
                                         "name": body.get("name") or body["video"], "credits": 0.38,
                                         "credits_refunded": False, "result": None, "markdown": None, "error": None,
                                         "polls": 0}
                return self._ok(self._strip(state.breakdowns[brk]), 202)
            if api.startswith("/breakdowns/") and method == "GET":
                brk = state.breakdowns[api.split("/")[-1]]
                brk["polls"] += 1
                if brk["polls"] >= 1:
                    brk.update({"status": "succeeded", "stage": "complete", "markdown": "# 拆解\n钩子：痛点提问",
                                "result": {"hook_type": "痛点提问", "segments": [{"start": 0, "end": 3, "role": "钩子"}]}})
                return self._ok(self._strip(brk))
            if api == "/breakdowns" and method == "GET":
                return self._ok({"object": "list", "data": [self._strip(b) for b in state.breakdowns.values()]})
            if api == "/clone-plans" and method == "POST":
                plan_id = "cpl_" + ("%016d" % (len(state.plans) + 1))
                state.plans[plan_id] = {"id": plan_id, "object": "clone_plan", "status": "processing",
                                        "mode": body.get("mode", "structure"), "breakdown_id": body["breakdown_id"],
                                        "result": None, "error": None, "assistant_quota_remaining": 149,
                                        "request": body}
                return self._ok(self._strip(state.plans[plan_id]), 202)
            if api.startswith("/clone-plans/") and method == "GET":
                plan = state.plans[api.split("/")[-1]]
                plan["status"] = "succeeded"
                plan["result"] = {"seconds": 10, "setting": "厨房",
                                  "shots": [{"index": 0, "seconds": 5, "role": "钩子", "visual": "手拿杯子", "line": "Hi"},
                                            {"index": 1, "seconds": 5, "role": "卖点", "visual": "倒水", "line": "Keeps cold"}],
                                  "generation": {"input": {"prompt": "镜头脚本", "images": ["https://img.test/a.jpg"]},
                                                 "suggested_parameters": {"duration": 10, "aspect_ratio": "9:16"},
                                                 "notes": ["示例"]}}
                return self._ok(self._strip(plan))
            if api == "/canvas/boards" and method == "POST":
                board_id = state.next_id("board_")
                state.boards[board_id] = {"id": board_id, "revision": 1}
                return self._ok({"id": board_id, "revision": 1})
            if api.startswith("/canvas/boards/") and api.endswith("/generations") and method == "POST":
                board = state.boards[api.split("/")[3]]
                if state.canvas_always_conflict or body.get("expected_revision") != board["revision"]:
                    return self._err(409, "canvas_conflict", "stale")
                board["revision"] += 1
                return self._ok({"revision": board["revision"], "board_url": "https://canvas.test/" + board["id"]})
            if api.startswith("/canvas/boards/") and method == "GET":
                return self._ok(state.boards[api.split("/")[3]])
            return self._err(404, "not_found", "no route %s %s" % (method, path))

        @staticmethod
        def _public(task):
            return {k: v for k, v in task.items() if k not in ("polls", "request")}

        @staticmethod
        def _strip(item):
            return {k: v for k, v in item.items() if k not in ("polls", "request")}

        def do_GET(self):
            self._handle("GET")

        def do_POST(self):
            self._handle("POST")

        def do_PUT(self):
            self._handle("PUT")

    return Handler


class MockServer:
    def __init__(self):
        self.state = State()
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(self.state, lambda: self.origin))
        self.origin = "http://127.0.0.1:%d" % self.httpd.server_address[1]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def base(self):
        return self.origin + "/api/v1"

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.httpd.shutdown()
        self.httpd.server_close()

    def posts(self, path):
        return [r for r in self.state.requests if r[0] == "POST" and r[1] == "/api/v1" + path]
