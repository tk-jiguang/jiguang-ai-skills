#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""极光 AI 命令行：给 Agent Skills 用的图片 / 视频生成客户端。

只用 Python 标准库（3.9+），不需要 pip install。
所有扣费操作默认只预览报价，加 --yes 才真正提交。

常用：
  python3 jiguang.py set-key                      # 保存 API Key（从标准输入读取）
  python3 jiguang.py check                        # 检查 Key 是否可用（不扣费）
  python3 jiguang.py models --type image          # 查模型和价格（不扣费）
  python3 jiguang.py generate --model gpt-image-2.6 --prompt "..." --image ./p.jpg \
      --param aspect_ratio=1:1 --yes --wait --download out/
  python3 jiguang.py breakdown ./viral.mp4 --yes --wait --out out/breakdown
  python3 jiguang.py clone-plan --breakdown brk_123 --product-name 保温杯 --seconds 10 --wait

防重复扣费：幂等键按「模型 + 提示词 + 最终参数 + 素材内容（本地文件按 sha256）」计算，
同一条命令无论重跑多少次、本地素材是否重新上传，都不会建出第二个任务。

文档：https://vi.91jiguang.com/api/v1/agent-guide.md
"""
from __future__ import annotations

import argparse
import getpass
import hashlib
import http.client
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

VERSION = "1.0.0"
DEFAULT_BASE = "https://vi.91jiguang.com/api/v1"
SITE = "https://vi.91jiguang.com"
KEY_FILE = os.path.join(os.path.expanduser("~"), ".config", "jiguang", "api_key")
CACHE_FILE = os.path.join(os.path.expanduser("~"), ".cache", "jiguang", "uploads.json")
UPLOAD_LIMIT = 20 * 1024 * 1024
TERMINAL = ("succeeded", "failed", "canceled")
MIME_BY_EXT = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
    ".webp": "image/webp", ".mp4": "video/mp4",
}
EXT_BY_MIME = {"image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png", "image/webp": ".webp",
               "image/gif": ".gif", "video/mp4": ".mp4", "video/quicktime": ".mov", "video/webm": ".webm"}
CREDIT_YUAN = 1  # 主站 2026-12-13 起 1 积分 = ¥1（之前 ¥0.5），只用于给用户一个大概的人民币数
EXIT_API = 2      # 接口返回错误
EXIT_TASK = 3     # 任务失败 / 超时
EXIT_USAGE = 4    # 参数或本地文件问题
RETRY_STATUS = (408, 425, 429, 500, 502, 503, 504)
NO_RETRY_CODES = ("concurrency_limit_exceeded", "assistant_quota_exceeded", "clone_plan_daily_limit",
                  "openapi_disabled", "insufficient_credits", "invalid_api_key")


class ApiError(Exception):
    def __init__(self, status, code, message, request_id=None, retry_after=None):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.request_id = request_id
        self.retry_after = retry_after

    def describe(self):
        hint = ERROR_HINTS.get(self.code, "")
        if not hint and "in_progress" in (self.code or ""):
            hint = ERROR_HINTS["idempotency_in_progress"]
        parts = ["接口报错 HTTP %s %s：%s" % (self.status, self.code or "", self.message)]
        if hint:
            parts.append("处理办法：" + hint)
        if self.request_id:
            parts.append("request_id：%s（联系客服时提供）" % self.request_id)
        return "\n".join(parts)


class UsageError(Exception):
    pass


ERROR_HINTS = {
    "invalid_api_key": "Key 不对或已重置，到 %s/developer 复制最新 Key 后重新 set-key" % SITE,
    "missing_api_key": "还没配置 Key：到 %s/developer 创建 API Key，再运行 set-key" % SITE,
    "insufficient_credits": "积分不足，请到 %s 充值后再试" % SITE,
    "invalid_parameters": "运行 models / model <id> 看最新参数，按目录修正后再试",
    "model_changed": "模型目录有变化，重新运行 model <id> 按最新参数提交",
    "prompt_too_long": "缩短提示词（按 UTF-8 字节计）",
    "idempotency_conflict": ("这个任务之前已经提交过（同一份提示词、参数和素材）。先运行 list 找到原来的 gen_ 任务查结果，"
                             "不要加 --variant 重交；只有用户明确要再出一版不同的结果时才加 --variant 2"),
    "idempotency_in_progress": "上一次同样的提交还在处理，等几十秒后原样重跑同一条命令，不要加 --variant",
    "concurrency_limit_exceeded": "未完成任务太多，等已有任务结束再提交",
    "openapi_disabled": "站点暂未开放 API，请联系客服",
    "breakdown_not_ready": "拆解还没完成，等 breakdown-get 返回 succeeded 再改写",
    "assistant_quota_exceeded": "今天的改写次数用完了，明天再来",
    "clone_plan_daily_limit": "今天的改写次数用完了，明天再来",
    "unexpected_redirect": "接口地址发生跳转，为保护 Key 已停止。检查 JIGUANG_BASE_URL 是否正确",
    "network_error": "网络不稳定。已提交过的任务不会丢，稍后原样重跑同一条命令（不会重复扣费），或用 list 查看",
}


# ---------------------------------------------------------------- 基础设施

def eprint(*args):
    print(*args, file=sys.stderr)


def base_url():
    return os.environ.get("JIGUANG_BASE_URL", DEFAULT_BASE).rstrip("/")


def read_key():
    for name in ("JIGUANG_API_KEY", "AI_MEDIA_API_KEY"):
        value = os.environ.get(name, "").strip()
        if value:
            return value
    try:
        with open(KEY_FILE, "r", encoding="utf-8") as handle:
            value = handle.read().strip()
            if value:
                return value
    except OSError:
        pass
    raise ApiError(0, "missing_api_key", "没有找到 API Key（环境变量 JIGUANG_API_KEY 或 %s）" % KEY_FILE)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """接口请求不跟随跳转，避免把 Authorization 头带到别的域名。"""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_API_OPENER = urllib.request.build_opener(_NoRedirect)


def yuan(credits):
    return "约 ¥%s，按 1 积分≈¥%s 估算，以账户实际为准" % (_fmt(credits * CREDIT_YUAN), _fmt(CREDIT_YUAN))


def request_json(method, path, body=None, idempotency_key=None, retries=6, key=None):
    """调用极光接口，返回 body["data"]。

    带幂等键的请求和 GET 在 408/409 处理中/429/5xx/网络错误时按同一个幂等键自动重试；
    没有幂等键的 POST 不自动重试，避免重复创建。
    """
    url = path if path.startswith("http") else base_url() + path
    headers = {
        "Authorization": "Bearer " + (key or read_key()),
        "Accept": "application/json",
        "User-Agent": "jiguang-ai-skills/" + VERSION,
    }
    data = None
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if idempotency_key:
        headers["Idempotency-Key"] = idempotency_key
    can_retry = method == "GET" or bool(idempotency_key)
    attempt = 0
    while True:
        attempt += 1
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with _API_OPENER.open(req, timeout=60) as resp:
                raw = resp.read().decode("utf-8")
            try:
                payload = json.loads(raw or "{}")
            except ValueError:
                raise ApiError(resp.status, "bad_response", "接口返回的不是 JSON：%s" % raw[:200])
            return payload.get("data", payload)
        except urllib.error.HTTPError as err:
            if 300 <= err.code < 400:
                raise ApiError(err.code, "unexpected_redirect", "接口跳转到 %s" % err.headers.get("Location"))
            raw = err.read().decode("utf-8", "replace")
            try:
                payload = json.loads(raw)
            except ValueError:
                payload = {}
            error = payload.get("error") or {}
            retry_after = err.headers.get("Retry-After")
            api_err = ApiError(
                err.code,
                error.get("code") or ("http_%s" % err.code),
                error.get("message") or raw[:300] or err.reason,
                payload.get("request_id") or err.headers.get("X-Request-Id"),
                retry_after,
            )
            retryable = (err.code in RETRY_STATUS or (err.code == 409 and "in_progress" in api_err.code)) \
                and api_err.code not in NO_RETRY_CODES
            if retryable and can_retry and attempt < retries:
                wait = _retry_seconds(retry_after, attempt)
                eprint("接口暂时没处理完（HTTP %s %s），%s 秒后用同一个幂等键重试……" % (err.code, api_err.code, wait))
                time.sleep(wait)
                continue
            raise api_err
        except (urllib.error.URLError, OSError, http.client.HTTPException) as err:
            if can_retry and attempt < retries:
                wait = _retry_seconds(None, attempt)
                eprint("网络错误（%s），%s 秒后重试……" % (err, wait))
                time.sleep(wait)
                continue
            raise ApiError(0, "network_error", "网络错误：%s" % err)


def _retry_seconds(retry_after, attempt):
    try:
        if retry_after:
            return max(1, min(120, int(float(retry_after))))
    except ValueError:
        pass
    return min(60, 2 ** attempt)


def stable_key(prefix, identity, variant=None):
    """按请求内容算幂等键。identity 里本地文件用 sha256 表示，不用上传后的 asset id。"""
    canonical = json.dumps(identity, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if variant not in (None, "", 1, "1"):
        canonical += "|variant=%s" % variant
    return "%s-%s" % (prefix, hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:40])


def parse_value(text):
    lowered = text.strip().lower()
    if lowered in ("true", "false"):
        return lowered == "true"
    if re.fullmatch(r"-?\d+", text.strip()):
        return int(text)
    if re.fullmatch(r"-?\d+\.\d+", text.strip()):
        return float(text)
    return text


def parse_params(pairs):
    params = {}
    for pair in pairs or []:
        if "=" not in pair:
            raise UsageError("参数格式应为 名称=值，例如 aspect_ratio=1:1，收到：%s" % pair)
        name, value = pair.split("=", 1)
        params[name.strip()] = parse_value(value)
    return params


def read_text_arg(text, file_path):
    if file_path:
        with open(file_path, "r", encoding="utf-8") as handle:
            return handle.read().strip()
    return (text or "").strip()


def print_json(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def ensure_dir(path):
    if path:
        os.makedirs(path, exist_ok=True)


def _fmt(number):
    return ("%.2f" % number).rstrip("0").rstrip(".")


# ---------------------------------------------------------------- 模型与报价

_MODELS_CACHE = None


def list_models():
    global _MODELS_CACHE
    if _MODELS_CACHE is None:
        data = request_json("GET", "/models")
        _MODELS_CACHE = data.get("data", data) if isinstance(data, dict) else data
    return _MODELS_CACHE


def find_model(model_id):
    models = list_models()
    for model in models:
        if model["id"] == model_id:
            return model
    if re.match(r"^unified:\d+$", model_id):
        raise UsageError("%s 是旧的编号写法，本工具需要按目录校验参数和报价，请改用 models 列出的 id" % model_id)
    lowered = model_id.lower()
    candidates = [m for m in models if lowered in (m["id"] + " " + m.get("name", "")).lower()]
    hint = "，接近的有：" + "、".join(m["id"] for m in candidates[:6]) if candidates else ""
    raise UsageError("目录里没有模型 %s%s。先运行 models 查看可用 id" % (model_id, hint))


def is_animated_model(model):
    text = (model.get("id", "") + " " + model.get("name", "") + " " + model.get("description", "")).lower()
    return "gif" in text or "动图" in text


def credit_range(model):
    pricing = model.get("pricing", {})
    values = [r["credits"] for r in pricing.get("rules", [])]
    if not values:
        return "未定价"
    lo, hi = min(values), max(values)
    if pricing.get("multiplier"):
        unit = "/张" if model.get("type") == "image" else "/条"
    else:
        unit = "/次"
    text = ("%s 积分%s" % (_fmt(lo), unit)) if lo == hi else ("%s–%s 积分%s" % (_fmt(lo), _fmt(hi), unit))
    surcharge = pricing.get("reference_video") or {}
    extra = []
    if surcharge.get("credits_per_second"):
        extra.append("%s 积分/秒" % _fmt(surcharge["credits_per_second"]))
    if surcharge.get("credits_per_task"):
        extra.append("%s 积分/次" % _fmt(surcharge["credits_per_task"]))
    if extra:
        text += "（带参考视频另加 %s）" % " + ".join(extra)
    return text


def declared_defaults(model):
    return {spec["name"]: spec["default"] for spec in model.get("parameters", []) if "default" in spec}


def request_params(model, user_params):
    """真正发给接口的参数：模型声明的默认值 + 用户指定的值。

    把默认值写全，保证「写不写默认参数」得到同一个请求体和同一个幂等键。
    只在 fixed_parameters 里、值又相同的参数不发送（接口会自己套用）。
    """
    declared = {spec["name"] for spec in model.get("parameters", [])}
    fixed = model.get("fixed_parameters") or {}
    params = declared_defaults(model)
    for name, value in (user_params or {}).items():
        if name not in declared and name in fixed and fixed[name] == value:
            continue
        params[name] = value
    return params


def effective_params(model, user_params):
    params = declared_defaults(model)
    params.update(user_params or {})
    params.update(model.get("fixed_parameters") or {})
    return params


def validate_params(model, user_params):
    """按目录校验参数，返回 (最终参数, 问题列表)。"""
    problems = []
    specs = {p["name"]: p for p in model.get("parameters", [])}
    fixed = model.get("fixed_parameters") or {}
    for name, value in (user_params or {}).items():
        if name in fixed and fixed[name] != value:
            problems.append("参数 %s 在这个模型上固定为 %s，不能改成 %s" % (name, fixed[name], value))
            continue
        spec = specs.get(name)
        if spec is None:
            if name not in fixed:
                problems.append("模型 %s 没有参数 %s（可用：%s）" % (model["id"], name, "、".join(specs) or "无"))
            continue
        options = [o.get("value") for o in spec.get("options", [])]
        if options and value not in options:
            problems.append("参数 %s=%s 不在可选值里：%s" % (name, value, "、".join(str(o) for o in options)))
        if spec.get("type") == "number":
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                problems.append("参数 %s 应该是数字" % name)
            else:
                if "min" in spec and value < spec["min"]:
                    problems.append("参数 %s 最小 %s" % (name, spec["min"]))
                if "max" in spec and value > spec["max"]:
                    problems.append("参数 %s 最大 %s" % (name, spec["max"]))
                if spec.get("integer") and int(value) != value:
                    problems.append("参数 %s 要整数" % name)
    final = effective_params(model, user_params)
    combos = (model.get("parameter_constraints") or {}).get("allowed_combinations") or []
    if combos and not any(all(final.get(k) == v for k, v in row.items()) for row in combos):
        relevant = sorted({k for row in combos for k in row})
        current = ", ".join("%s=%s" % (k, final.get(k)) for k in relevant if k in final)
        problems.append("参数组合不被支持（%s）。运行 model %s 查看 allowed_combinations" % (current, model["id"]))
    return final, problems


def check_media(model, final, image_count, durations):
    """按模型目录检查参考图 / 参考视频的数量和时长限制（含生成模式的附加限制）。"""
    problems = []
    caps = model.get("input", {})
    icaps = caps.get("images", {}) or {}
    vcaps = caps.get("videos", {}) or {}
    max_images = icaps.get("max_count", 0)
    min_images = icaps.get("min_count", 0) or 0
    required = bool(icaps.get("required"))
    mode = final.get("mode")
    mode_caps = ((caps.get("modes") or {}).get(mode) or {}).get("images") if mode is not None else None
    label = "参考图"
    if mode_caps:
        max_images = min(max_images, mode_caps.get("max_count", max_images))
        min_images = max(min_images, mode_caps.get("min_count", 0) or 0)
        required = required or bool(mode_caps.get("required"))
        label = "生成模式 %s 的参考图" % mode
    if image_count > max_images:
        problems.append("%s最多 %d 张，传了 %d 张" % (label, max_images, image_count))
    if image_count < min_images or (required and image_count == 0):
        problems.append("%s至少要 %d 张" % (label, max(min_images, 1)))
    video_count = len(durations)
    if video_count > vcaps.get("max_count", 0):
        problems.append("这个模型最多 %d 条参考视频，传了 %d 条" % (vcaps.get("max_count", 0), video_count))
    if vcaps.get("required") and video_count == 0:
        problems.append("这个模型必须传参考视频")
    if video_count:
        total = sum(durations)
        output = final.get("duration")
        if vcaps.get("max_images_with_videos") is not None and image_count > vcaps["max_images_with_videos"]:
            problems.append("带参考视频时参考图最多 %s 张" % vcaps["max_images_with_videos"])
        if vcaps.get("max_duration_seconds") and max(durations) > vcaps["max_duration_seconds"]:
            problems.append("每条参考视频最长 %s 秒，先剪短" % _fmt(vcaps["max_duration_seconds"]))
        if vcaps.get("max_total_duration_seconds") and total > vcaps["max_total_duration_seconds"]:
            problems.append("参考视频合计最长 %s 秒" % _fmt(vcaps["max_total_duration_seconds"]))
        if isinstance(output, (int, float)):
            if vcaps.get("max_output_seconds_with_videos") and output > vcaps["max_output_seconds_with_videos"]:
                problems.append("带参考视频时成片最长 %s 秒" % _fmt(vcaps["max_output_seconds_with_videos"]))
            if vcaps.get("output_within_reference_duration") and output > total:
                problems.append("成片不能比参考视频长（参考视频合计 %s 秒）" % _fmt(total))
            if vcaps.get("max_total_with_output_seconds") and total + output > vcaps["max_total_with_output_seconds"]:
                problems.append("参考视频合计 + 成片时长不能超过 %s 秒" % _fmt(vcaps["max_total_with_output_seconds"]))
    return problems


def quote(model, final_params, video_durations=None):
    rules = model.get("pricing", {}).get("rules", [])
    matched = [r for r in rules if all(final_params.get(k) == v for k, v in (r.get("when") or {}).items())]
    if not matched:
        return None
    rule = max(matched, key=lambda r: len(r.get("when") or {}))
    total = float(rule["credits"])
    multiplier = (model.get("pricing", {}).get("multiplier") or {}).get("parameter")
    if multiplier:
        total *= float(final_params.get(multiplier, 1) or 1)
    surcharge = model.get("pricing", {}).get("reference_video")
    if surcharge and video_durations:
        seconds = int(-(-sum(video_durations) // 1))
        total += seconds * float(surcharge.get("credits_per_second") or 0)
        total += float(surcharge.get("credits_per_task") or 0)
    return round(total, 4)


def summarize_model(model):
    params = []
    for spec in model.get("parameters", []):
        options = [str(o.get("value")) for o in spec.get("options", [])]
        if options:
            params.append("%s[%s]" % (spec["name"], "/".join(options[:12])))
        elif spec.get("type") == "number":
            params.append("%s[%s–%s]" % (spec["name"], spec.get("min", ""), spec.get("max", "")))
        else:
            params.append(spec["name"])
    images = model.get("input", {}).get("images", {}).get("max_count", 0)
    videos = model.get("input", {}).get("videos", {}).get("max_count", 0)
    return {
        "id": model["id"],
        "name": model.get("name", ""),
        "type": model.get("type"),
        "price": credit_range(model),
        "max_images": images,
        "max_videos": videos,
        "animated": is_animated_model(model),
        "watermark": "有水印" in model.get("name", ""),
        "params": params,
        "description": model.get("description", ""),
    }


# ---------------------------------------------------------------- 本地素材与上传

_CACHE_WARNED = False


def _account_tag():
    try:
        key = read_key()
    except ApiError:
        key = ""
    return hashlib.sha256((base_url() + "|" + key).encode("utf-8")).hexdigest()[:16]


def _load_cache():
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
            return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _save_cache_entry(entry_key, value):
    """原子写入上传缓存；写不了只提示一次（不影响防重复扣费，幂等键不依赖缓存）。"""
    global _CACHE_WARNED
    try:
        ensure_dir(os.path.dirname(CACHE_FILE))
        cache = _load_cache()
        now = time.time()
        cache = {k: v for k, v in cache.items() if now - v.get("at", 0) < 24 * 3600}
        cache[entry_key] = value
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(CACHE_FILE), prefix=".uploads-")
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(cache, handle)
        os.replace(tmp, CACHE_FILE)
    except OSError as err:
        if not _CACHE_WARNED:
            eprint("提示：上传缓存写不进 %s（%s），同一文件下次会重新上传；不会因此重复扣费。" % (CACHE_FILE, err))
            _CACHE_WARNED = True


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_remote_or_asset(value):
    return bool(re.match(r"^(https?://|asset_)", value or "", re.I))


def check_local_file(path, caps=None, what="素材"):
    """检查本地素材能不能用，返回 (mime, 字节数)；不发任何请求。"""
    if not os.path.isfile(path):
        raise UsageError("找不到文件：%s" % path)
    ext = os.path.splitext(path)[1].lower()
    mime = MIME_BY_EXT.get(ext) or mimetypes.guess_type(path)[0]
    if mime not in MIME_BY_EXT.values():
        raise UsageError("只支持 jpg / png / webp / mp4，收到：%s" % path)
    size = os.path.getsize(path)
    if size > UPLOAD_LIMIT:
        raise UsageError("%s 有 %.1f MB，超过上传上限 20 MB。请先压缩（图片可转 jpg、缩小长边；视频可降码率）" % (path, size / 1048576))
    caps = caps or {}
    allowed = caps.get("allowed_mime_types")
    if allowed and mime not in allowed:
        raise UsageError("这个模型的%s只收 %s，%s 是 %s" % (what, "、".join(allowed), path, mime))
    if caps.get("max_file_bytes") and size > caps["max_file_bytes"]:
        raise UsageError("这个模型的%s单个最大 %.1f MB，%s 有 %.1f MB" % (what, caps["max_file_bytes"] / 1048576, path, size / 1048576))
    return mime, size


def media_identity(item):
    """幂等键里素材的写法：链接 / asset 原样，本地文件用内容 sha256。"""
    if is_remote_or_asset(item):
        return item
    return "sha256:" + file_sha256(item)


def upload_file(path, quiet=False):
    """把本地图片 / MP4 上传到当前账号，返回 asset_*。同一账号同一文件 24 小时内复用。"""
    mime, size = check_local_file(path)
    entry_key = "%s:%s" % (_account_tag(), file_sha256(path))
    hit = _load_cache().get(entry_key)
    if hit and time.time() - hit.get("at", 0) < 24 * 3600:
        if not quiet:
            eprint("复用已上传素材 %s ← %s" % (hit["asset"], path))
        return hit["asset"]
    asset = request_json("POST", "/uploads", {
        "file_name": os.path.basename(path)[:255],
        "mime_type": mime,
        "size_bytes": size,
    })
    upload = asset["upload"]
    with open(path, "rb") as handle:
        body = handle.read()
    put = urllib.request.Request(upload["url"], data=body, method=upload.get("method", "PUT"),
                                 headers=upload.get("headers") or {})
    last_error = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(put, timeout=300) as resp:
                resp.read()
            last_error = None
            break
        except urllib.error.HTTPError as err:
            raise ApiError(err.code, "upload_failed", "文件上传失败：%s" % err.read().decode("utf-8", "replace")[:300])
        except (urllib.error.URLError, OSError, http.client.HTTPException) as err:
            last_error = err
            time.sleep(2 ** attempt)
    if last_error is not None:
        raise ApiError(0, "network_error", "文件上传失败（网络）：%s" % last_error)
    _save_cache_entry(entry_key, {"asset": asset["id"], "at": time.time()})
    if not quiet:
        eprint("已上传 %s ← %s" % (asset["id"], path))
    return asset["id"]


def video_duration(path):
    """用 ffprobe 读视频时长（秒）；没有 ffprobe 返回 None。"""
    probe = shutil.which("ffprobe")
    if not probe:
        return None
    try:
        out = subprocess.run(
            [probe, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path],
            capture_output=True, text=True, timeout=30,
        ).stdout.strip()
        return round(float(out), 2) if out else None
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


# ---------------------------------------------------------------- 生成请求

def prepare_generation(args, model):
    """在本地检查并组装一个生成任务，不发任何请求。

    返回 dict：prompt、images、videos、durations（本地文件保留路径）、send_params、final、credits、identity。
    """
    prompt = read_text_arg(args.prompt, args.prompt_file)
    if not prompt:
        raise UsageError("缺少提示词：用 --prompt 或 --prompt-file")
    caps = model.get("input", {})
    limit = caps.get("prompt", {}).get("max_bytes")
    if limit and len(prompt.encode("utf-8")) > limit:
        raise UsageError("提示词 %d 字节，超过模型上限 %d 字节，请精简" % (len(prompt.encode("utf-8")), limit))
    images = []
    for item in args.image or []:
        if not is_remote_or_asset(item):
            check_local_file(item, caps.get("images"), "参考图")
        images.append(item)
    videos, durations = [], []
    for index, item in enumerate(args.video or []):
        given = None
        if args.video_duration and index < len(args.video_duration):
            given = float(args.video_duration[index])
        if item.startswith("asset_"):
            if given is None:
                raise UsageError("参考视频 %s 是 asset，需要用 --video-duration 给出秒数" % item)
        elif re.match(r"^https?://", item, re.I):
            raise UsageError("参考视频只收本地 MP4 或 asset_*，不收网络链接：%s" % item)
        else:
            check_local_file(item, caps.get("videos"), "参考视频")
            if given is None:
                given = video_duration(item)
            if given is None:
                raise UsageError("读不出 %s 的时长（没装 ffprobe），请用 --video-duration 指定秒数" % item)
        videos.append(item)
        durations.append(given)
    user_params = parse_params(args.param)
    final, problems = validate_params(model, user_params)
    problems += check_media(model, final, len(images), durations)
    if problems:
        raise UsageError("参数或素材不符合模型 %s 的要求：\n  - %s" % (model["id"], "\n  - ".join(problems)))
    send_params = request_params(model, user_params)
    identity = {"model": model["id"], "prompt": prompt, "parameters": send_params,
                "images": [media_identity(x) for x in images],
                "videos": [media_identity(x) for x in videos], "video_durations": durations}
    return {"model": model, "prompt": prompt, "images": images, "videos": videos, "durations": durations,
            "send_params": send_params, "final": final, "credits": quote(model, final, durations),
            "identity": identity}


def materialize(prep, quiet=False):
    """上传本地素材，返回可以 POST 的请求体（提交前一刻才调用）。"""
    body = {"model": prep["model"]["id"], "input": {"prompt": prep["prompt"]}, "parameters": prep["send_params"]}
    if prep["images"]:
        body["input"]["images"] = [x if is_remote_or_asset(x) else upload_file(x, quiet) for x in prep["images"]]
    if prep["videos"]:
        body["input"]["videos"] = [x if is_remote_or_asset(x) else upload_file(x, quiet) for x in prep["videos"]]
        body["input"]["video_durations"] = prep["durations"]
    return body


def require_price(credits, allow_unpriced, what="这个任务"):
    if credits is None and not allow_unpriced:
        raise UsageError("%s按目录匹配不到价格，用户确认时看不到要扣多少积分，已停止提交。"
                         "换一组参数后重新报价；确实要提交请先告诉用户价格未知，再加 --allow-unpriced" % what)


def describe_price(credits):
    if credits is None:
        return "未匹配到价格"
    return "%s 积分（%s）" % (_fmt(credits), yuan(credits))


# ---------------------------------------------------------------- 任务

def wait_generation(gen_id, timeout, interval):
    started = time.time()
    last = None
    while True:
        task = request_json("GET", "/generations/" + urllib.parse.quote(gen_id))
        status = task.get("status")
        label = task.get("statusLabel") or task.get("stage") or ""
        progress = task.get("progress")
        shown = ("%s%%" % int(progress)) if task.get("progressKnown") and progress is not None else label
        line = "%s %s %s" % (gen_id, status, shown)
        if line != last:
            eprint(line.strip())
            last = line
        if status in TERMINAL:
            return task
        if time.time() - started > timeout:
            raise TimeoutError(gen_id)
        time.sleep(interval)


def download_assets(task, directory, name=None):
    ensure_dir(directory)
    saved = []
    assets = task.get("output", {}).get("assets", [])
    for index, asset in enumerate(assets):
        url = asset["url"]
        ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
        if not ext or len(ext) > 5:
            ext = EXT_BY_MIME.get((asset.get("mime_type") or "").lower()) or ""
        stem = name or task["id"]
        suffix = "" if len(assets) == 1 else "-%d" % (index + 1)
        target = os.path.join(directory, "%s%s%s" % (stem, suffix, ext))
        req = urllib.request.Request(url, headers={"User-Agent": "jiguang-ai-skills/" + VERSION})
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                if not ext:
                    header_type = (resp.headers.get("Content-Type") or "").split(";")[0].strip().lower()
                    ext = EXT_BY_MIME.get(header_type) or (".mp4" if asset.get("type") == "video" else ".png")
                    target = os.path.join(directory, "%s%s%s" % (stem, suffix, ext))
                with open(target, "wb") as handle:
                    shutil.copyfileobj(resp, handle)
        except (urllib.error.URLError, OSError, http.client.HTTPException) as err:
            raise ApiError(0, "download_failed", "下载结果失败（%s）。任务已成功，可稍后运行 status %s --download %s 重新下载"
                           % (err, task["id"], directory))
        saved.append(target)
    return saved


def report_task(task, saved=None, as_json=False):
    if as_json:
        out = dict(task)
        if saved:
            out["saved_files"] = saved
        print_json(out)
        return
    status = task.get("status")
    print("任务 %s：%s（%s，%s 积分）" % (task.get("id"), status, task.get("model"), _fmt(task.get("credits") or 0)))
    for asset in task.get("output", {}).get("assets", []):
        size = ""
        if asset.get("width"):
            size = " %sx%s" % (int(asset["width"]), int(asset.get("height") or 0))
        if asset.get("duration"):
            size += " %ss" % _fmt(asset["duration"])
        print("  %s%s %s" % (asset.get("type"), size, asset.get("url")))
    for path in saved or []:
        print("  已保存：%s" % path)
    if status == "failed":
        error = task.get("error") or {}
        print("  失败原因：%s（积分会自动退回）" % (error.get("message") or error.get("code")))
    if status == "succeeded" and not saved:
        print("  提示：结果链接可能过期，记得及时下载（加 --download 目录）")


def finish_task(task, args):
    """提交之后的等待、下载、汇报。出错时提醒任务已经建好，避免 Agent 重新提交。"""
    try:
        if args.wait and task.get("status") not in TERMINAL:
            interval = args.interval or (12 if task.get("type") == "video" else 5)
            try:
                task = wait_generation(task["id"], args.timeout, interval)
            except TimeoutError:
                print("等待超时，任务还在跑：%s。稍后运行 status %s --wait 接着等，不要重新提交" % (task["id"], task["id"]))
                sys.exit(EXIT_TASK)
        saved = None
        if args.download and task.get("status") == "succeeded":
            saved = download_assets(task, args.download, getattr(args, "name", None))
    except ApiError as err:
        eprint("任务 %s 已经提交（已扣费），只是查询或下载时出错，用 status %s --wait 接着处理，不要重新提交。"
               % (task.get("id"), task.get("id")))
        raise err
    report_task(task, saved, args.json)
    if task.get("status") in ("failed", "canceled"):
        sys.exit(EXIT_TASK)


# ---------------------------------------------------------------- 子命令

def cmd_set_key(args):
    if args.key:
        eprint("提示：Key 写在命令行里会留在终端历史，下次建议用管道或交互输入。")
        key = args.key.strip()
    elif sys.stdin.isatty():
        key = getpass.getpass("粘贴极光 AI API Key（输入不显示）：").strip()
    else:
        key = sys.stdin.readline().strip()
    if not key:
        raise UsageError("没有读到 Key")
    models = request_json("GET", "/models", key=key)
    count = len(models.get("data", models)) if isinstance(models, dict) else len(models)
    ensure_dir(os.path.dirname(KEY_FILE))
    fd = os.open(KEY_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(key + "\n")
    os.chmod(KEY_FILE, 0o600)
    print("Key 可用（%d 个模型），已保存到 %s（权限 600）。" % (count, KEY_FILE))
    print("不要把 Key 写进项目文件、提交记录或截图。")


def cmd_check(args):
    models = list_models()
    images = [m for m in models if m.get("type") == "image"]
    videos = [m for m in models if m.get("type") == "video"]
    print("Key 可用：图片模型 %d 个，视频模型 %d 个。接口地址 %s" % (len(images), len(videos), base_url()))
    print("查模型、查任务不扣积分；创建任务才扣，失败自动退回。余额在 %s 查看。" % SITE)


def cmd_models(args):
    models = list_models()
    if args.type:
        models = [m for m in models if m.get("type") == args.type]
    if args.search:
        needle = args.search.lower()
        models = [m for m in models if needle in (m["id"] + m.get("name", "") + m.get("description", "")).lower()]
    rows = [summarize_model(m) for m in models]
    if args.json:
        print_json(rows)
        return
    if not rows:
        print("没有符合条件的模型")
        return
    for row in rows:
        refs = "参考图≤%s" % row["max_images"]
        if row["max_videos"]:
            refs += " 参考视频≤%s" % row["max_videos"]
        flags = "【动图】" if row["animated"] else ""
        print("%-28s %s%s｜%s｜%s" % (row["id"], row["name"], flags, row["price"], refs))
        if row["params"]:
            print("%-28s 参数：%s" % ("", "  ".join(row["params"])))
        if row["description"]:
            print("%-28s %s" % ("", row["description"]))
    print("\n挑模型提醒：做静态商品图别选【动图】模型；商用成片避开名称带「有水印」的模型，或先告诉用户。")
    print("价格以接口实时返回为准；网页价格表：%s/model-pricing" % SITE)


def cmd_model(args):
    model = dict(find_model(args.model_id))
    model.pop("logo", None)
    print_json(model)


def cmd_quote(args):
    model = find_model(args.model)
    user_params = parse_params(args.param)
    final, problems = validate_params(model, user_params)
    durations = [float(x) for x in (args.video_duration or [])]
    credits = quote(model, final, durations)
    result = {"model": model["id"], "parameters": final, "credits": credits, "problems": problems}
    if args.json:
        print_json(result)
        return
    for problem in problems:
        print("⚠ " + problem)
    shown = ", ".join("%s=%s" % kv for kv in final.items())
    if credits is None:
        print("%s（%s）这组参数没有匹配的价格，换一组参数" % (model["id"], shown))
    else:
        print("%s（%s）预计 %s 积分（%s）" % (model["id"], shown, _fmt(credits), yuan(credits)))


def cmd_upload(args):
    ids = [upload_file(path, quiet=args.json) for path in args.files]
    if args.json:
        print_json(ids)
    else:
        for path, asset in zip(args.files, ids):
            print("%s  %s" % (asset, path))


def cmd_generate(args):
    model = find_model(args.model)
    prep = prepare_generation(args, model)
    credits = prep["credits"]
    key = args.idempotency_key or stable_key("jgs", prep["identity"], args.variant)
    has_local = any(not is_remote_or_asset(x) for x in prep["images"] + prep["videos"])
    if not args.yes:
        if args.json:
            print_json({"dry_run": True, "estimated_credits": credits, "idempotency_key": key,
                        "model": model["id"], "parameters": prep["send_params"], "effective_parameters": prep["final"],
                        "images": prep["images"], "videos": prep["videos"], "video_durations": prep["durations"]})
            return
        print("【未提交，预览】模型 %s（%s）" % (model["id"], model.get("name", "")))
        print("参数：%s" % ", ".join("%s=%s" % kv for kv in prep["final"].items()))
        if prep["images"]:
            print("参考图：%s" % "、".join(prep["images"]))
        if prep["videos"]:
            print("参考视频：%s（%s 秒）" % ("、".join(prep["videos"]), prep["durations"]))
        print("预计扣费：%s" % describe_price(credits))
        if credits is None:
            print("⚠ 匹配不到价格：换一组参数重新报价，不要让用户在不知道价格的情况下确认。")
        if is_animated_model(model):
            print("⚠ 这是动图模型，静态商品图请换模型。")
        if has_local:
            print("本地文件会在加 --yes 提交时才上传。")
        print("跟用户确认后，在同一条命令末尾加 --yes 提交。")
        return
    require_price(credits, args.allow_unpriced)
    body = materialize(prep, quiet=args.json)
    task = request_json("POST", "/generations", body, idempotency_key=key)
    replay = "（之前提交过，返回原任务，没有重复扣费）" if task.get("idempotent_replay") else ""
    eprint("已提交 %s，%s %s" % (task.get("id"), describe_price(credits), replay))
    finish_task(task, args)


def cmd_status(args):
    task = request_json("GET", "/generations/" + urllib.parse.quote(args.gen_id))
    args.name = getattr(args, "name", None)
    finish_task(task, args)


def cmd_list(args):
    query = {"limit": args.limit}
    if args.status:
        query["status"] = args.status
    data = request_json("GET", "/generations?" + urllib.parse.urlencode(query))
    rows = data.get("data", data) if isinstance(data, dict) else data
    if args.json:
        print_json(rows)
        return
    for task in rows:
        urls = [a.get("url") for a in task.get("output", {}).get("assets", [])]
        print("%s  %-10s %-26s %s 积分  %s  %s" % (task.get("id"), task.get("status"), task.get("model"),
                                                  _fmt(task.get("credits") or 0), (task.get("created_at") or "")[:19],
                                                  urls[0] if urls else ""))


def _resolve_job_path(item, base_dir):
    """jobs.json 里的相对路径优先按 jobs 文件所在目录找，找不到再按当前目录。"""
    if not item or is_remote_or_asset(item) or os.path.isabs(item):
        return item
    candidate = os.path.join(base_dir, item)
    return candidate if os.path.exists(candidate) else item


def cmd_batch(args):
    """jobs 文件：JSON 数组，每项 {name, model, prompt 或 prompt_file, images[], videos[], video_durations[],
    params{}, variant}。相对路径按 jobs 文件所在目录解析。"""
    with open(args.jobs, "r", encoding="utf-8") as handle:
        jobs = json.load(handle)
    if isinstance(jobs, dict):
        jobs = jobs.get("jobs", [])
    if not jobs:
        raise UsageError("jobs 文件里没有任务")
    base_dir = os.path.dirname(os.path.abspath(args.jobs))
    names = [job.get("name") or "job-%02d" % (i + 1) for i, job in enumerate(jobs)]
    duplicated = sorted({n for n in names if names.count(n) > 1})
    if duplicated:
        raise UsageError("jobs 里的 name 重复了：%s（下载文件会互相覆盖）" % "、".join(duplicated))
    prepared, total, unknown, seen = [], 0.0, [], {}
    for name, job in zip(names, jobs):
        if not job.get("model"):
            raise UsageError("任务 %s 缺少 model" % name)
        model = find_model(job["model"])
        ns = argparse.Namespace(
            prompt=job.get("prompt"), prompt_file=_resolve_job_path(job.get("prompt_file"), base_dir),
            image=[_resolve_job_path(x, base_dir) for x in job.get("images") or []],
            video=[_resolve_job_path(x, base_dir) for x in job.get("videos") or []],
            video_duration=job.get("video_durations") or [],
            param=["%s=%s" % (k, v) for k, v in (job.get("params") or {}).items()])
        try:
            prep = prepare_generation(ns, model)
        except UsageError as err:
            raise UsageError("任务 %s：%s" % (name, err))
        key = stable_key("jgs", prep["identity"], job.get("variant"))
        if key in seen:
            raise UsageError("任务 %s 和 %s 的模型、提示词、参数、素材完全一样，会被合并成同一个任务。"
                             "要多出几版，请给它们写不同的 \"variant\"（如 2、3）" % (seen[key], name))
        seen[key] = name
        prepared.append((name, model, prep, key))
        if prep["credits"] is None:
            unknown.append(name)
        else:
            total += prep["credits"]
    if not args.yes:
        if args.json:
            print_json({"dry_run": True, "count": len(prepared), "estimated_credits": total, "unpriced": unknown,
                        "jobs": [{"name": n, "model": m["id"], "estimated_credits": p["credits"]}
                                 for n, m, p, k in prepared]})
            return
        print("【未提交，预览】共 %d 个任务，预计合计 %s 积分（%s）" % (len(prepared), _fmt(total), yuan(total)))
        for name, model, prep, key in prepared:
            print("  %-18s %-26s %s 积分  %s" % (name, model["id"], "?" if prep["credits"] is None else _fmt(prep["credits"]),
                                               prep["prompt"][:60].replace("\n", " ")))
        if unknown:
            print("  ⚠ 这些任务匹配不到价格，提交会被拦下：%s" % "、".join(unknown))
        print("本地文件会在加 --yes 提交时才上传。跟用户确认数量和总价后，加 --yes 提交。")
        return
    if unknown:
        require_price(None, args.allow_unpriced, "任务 %s " % "、".join(unknown))
    submitted = []
    try:
        for name, model, prep, key in prepared:
            body = materialize(prep, quiet=args.json)  # 上传完立刻创建，不集中预存素材
            task = request_json("POST", "/generations", body, idempotency_key=key)
            eprint("已提交 %-18s %s" % (name, task.get("id")))
            submitted.append((name, task))
    except (ApiError, UsageError):
        if submitted:
            eprint("中途出错。已提交的任务：%s。原样重跑同一条命令会接上（已提交的不会重复扣费）。"
                   % "、".join("%s=%s" % (n, t.get("id")) for n, t in submitted))
        raise
    results = []
    for name, task in submitted:
        if args.wait and task.get("status") not in TERMINAL:
            interval = args.interval or (12 if task.get("type") == "video" else 5)
            try:
                task = wait_generation(task["id"], args.timeout, interval)
            except TimeoutError:
                results.append({"name": name, "id": task["id"], "status": "timeout", "urls": [], "saved_files": []})
                continue
        saved = []
        if args.download and task.get("status") == "succeeded":
            try:
                saved = download_assets(task, args.download, name)
            except ApiError as err:
                eprint(err.message)
        results.append({"name": name, "id": task["id"], "status": task.get("status"),
                        "urls": [a.get("url") for a in task.get("output", {}).get("assets", [])],
                        "saved_files": saved, "error": task.get("error")})
    manifest = None
    if args.download:
        ensure_dir(args.download)
        manifest = os.path.join(args.download, "manifest.json")
        with open(manifest, "w", encoding="utf-8") as handle:
            json.dump(results, handle, ensure_ascii=False, indent=2)
    if args.json:
        print_json(results)
    else:
        for row in results:
            print("%-18s %s %-10s %s" % (row["name"], row["id"], row["status"],
                                        " ".join(row.get("saved_files") or row.get("urls") or [])))
        if manifest:
            print("名称 → 文件清单：%s" % manifest)
        pending = [r["id"] for r in results if r["status"] not in TERMINAL]
        if pending:
            print("还没完成的任务用 status <gen_id> --wait 接着等，不要重新提交：%s" % " ".join(pending))
    if any(r["status"] in ("failed", "canceled", "timeout") for r in results):
        sys.exit(EXIT_TASK)


def write_outputs(prefix, data, markdown=None):
    if not prefix:
        return []
    ensure_dir(os.path.dirname(prefix) or ".")
    paths = [prefix + ".json"]
    with open(paths[0], "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
    if markdown:
        paths.append(prefix + ".md")
        with open(paths[1], "w", encoding="utf-8") as handle:
            handle.write(markdown)
    return paths


def poll(path, timeout, interval, label):
    started = time.time()
    last = None
    while True:
        data = request_json("GET", path)
        state = "%s %s" % (data.get("status"), data.get("stage") or "")
        if state != last:
            eprint("%s %s" % (label, state.strip()))
            last = state
        if data.get("status") in ("succeeded", "failed", "canceled"):
            return data
        if time.time() - started > timeout:
            raise TimeoutError(label)
        time.sleep(interval)


def cmd_breakdown(args):
    source = args.video
    if not source.startswith("asset_"):
        if not os.path.isfile(source):
            raise UsageError("找不到视频：%s（爆款拆解只收本地 MP4，≤20MB、≤60 秒）" % source)
        if os.path.splitext(source)[1].lower() != ".mp4":
            raise UsageError("爆款拆解只收 MP4，请先转换：ffmpeg -i 原片 -c:v libx264 -c:a aac out.mp4")
        check_local_file(source)
        seconds = video_duration(source)
        if seconds and seconds > 60:
            raise UsageError("视频 %.1f 秒，超过 60 秒上限。先截取：ffmpeg -i %s -t 60 -c copy cut.mp4" % (seconds, source))
    identity = {"video": media_identity(source), "name": args.name}
    key = args.idempotency_key or stable_key("jgb", identity)
    if not args.yes:
        print("【未提交，预览】爆款拆解 %s，按拆解单价扣积分（当前约 0.19 积分/条，以实际扣费为准；失败自动退回）。"
              "确认后加 --yes。" % source)
        return
    body = {"video": source if source.startswith("asset_") else upload_file(source, quiet=args.json)}
    if args.name:
        body["name"] = args.name
    data = request_json("POST", "/breakdowns", body, idempotency_key=key)
    eprint("已提交拆解 %s%s" % (data.get("id"), "（之前提交过，返回原拆解）" if data.get("idempotent_replay") else ""))
    if args.wait and data.get("status") not in ("succeeded", "failed", "canceled"):
        try:
            data = poll("/breakdowns/" + data["id"], args.timeout, 10, data["id"])
        except TimeoutError:
            print("等待超时，稍后运行：breakdown-get %s --wait（不要重新提交）" % data["id"])
            sys.exit(EXIT_TASK)
    report_breakdown(data, args)


def cmd_breakdown_get(args):
    path = "/breakdowns/" + urllib.parse.quote(args.breakdown_id)
    data = request_json("GET", path)
    if args.wait and data.get("status") not in ("succeeded", "failed", "canceled"):
        data = poll(path, args.timeout, 10, args.breakdown_id)
    report_breakdown(data, args)


def report_breakdown(data, args):
    saved = write_outputs(args.out, data, data.get("markdown"))
    if args.json:
        print_json(data)
    else:
        print("拆解 %s：%s" % (data.get("id"), data.get("status")))
        if data.get("status") == "succeeded":
            print(data.get("markdown") or json.dumps(data.get("result"), ensure_ascii=False, indent=2))
        elif data.get("error"):
            print("失败原因：%s（积分已退回：%s）" % (data["error"].get("message"), data.get("credits_refunded")))
        for path in saved:
            print("已保存：%s" % path)
    if data.get("status") in ("failed", "canceled"):
        sys.exit(EXIT_TASK)


def cmd_breakdowns(args):
    data = request_json("GET", "/breakdowns")
    rows = data.get("data", data) if isinstance(data, dict) else data
    if args.json:
        print_json(rows)
        return
    for row in rows:
        print("%s  %-10s %s  %s" % (row.get("id"), row.get("status"), (row.get("created_at") or "")[:19], row.get("name")))


def cmd_clone_plan(args):
    """改写不扣积分，但会占每日改写次数；本地商品图 / 人物图 / 参考视频会上传到用户账号。"""
    body = {"breakdown_id": args.breakdown, "product_name": args.product_name}
    selling = read_text_arg(args.selling_points, args.selling_points_file)
    if selling:
        body["selling_points"] = selling
    for field in ("mode", "strength", "language", "seconds", "instruction", "setting", "shot_index",
                  "source_video_seconds"):
        value = getattr(args, field, None)
        if value is not None:
            body[field] = value
    if args.no_face:
        body["no_face"] = True
    product_images = list(args.product_image or [])
    person_images = list(args.person_image or [])
    for item in product_images + person_images:
        if not is_remote_or_asset(item):
            check_local_file(item)
    source_video = args.source_video
    if source_video and not source_video.startswith("asset_"):
        check_local_file(source_video)
        if "source_video_seconds" not in body:
            seconds = video_duration(source_video)
            if seconds is None:
                raise UsageError("读不出 %s 的时长，请加 --source-video-seconds" % source_video)
            body["source_video_seconds"] = seconds
    if args.current_file:
        with open(args.current_file, "r", encoding="utf-8") as handle:
            current = json.load(handle)
        if isinstance(current, dict):
            previous = current.get("result") or current
            if args.shot_index is not None and "setting" not in body and previous.get("setting"):
                body["setting"] = previous["setting"]
            current = previous.get("shots", current)
        body["current"] = [{k: shot[k] for k in ("seconds", "visual", "line") if shot.get(k) is not None}
                           for shot in current]
    identity = dict(body)
    identity["product_images"] = [media_identity(x) for x in product_images]
    identity["person_images"] = [media_identity(x) for x in person_images]
    identity["source_video"] = media_identity(source_video) if source_video else None
    key = args.idempotency_key or stable_key("jgc", identity, args.variant)
    if product_images:
        body["product_images"] = [x if is_remote_or_asset(x) else upload_file(x, quiet=args.json) for x in product_images]
    if person_images:
        body["person_images"] = [x if is_remote_or_asset(x) else upload_file(x, quiet=args.json) for x in person_images]
    if source_video:
        body["source_video"] = source_video if source_video.startswith("asset_") else upload_file(source_video, quiet=args.json)
    data = request_json("POST", "/clone-plans", body, idempotency_key=key)
    eprint("已提交改写 %s" % data.get("id"))
    if args.wait and data.get("status") not in ("succeeded", "failed"):
        try:
            data = poll("/clone-plans/" + data["id"], args.timeout, 6, data["id"])
        except TimeoutError:
            print("等待超时，稍后运行：clone-plan-get %s --wait（不要重新提交）" % data["id"])
            sys.exit(EXIT_TASK)
    report_clone_plan(data, args)


def cmd_clone_plan_get(args):
    path = "/clone-plans/" + urllib.parse.quote(args.plan_id)
    data = request_json("GET", path)
    if args.wait and data.get("status") not in ("succeeded", "failed"):
        data = poll(path, args.timeout, 6, args.plan_id)
    report_clone_plan(data, args)


def report_clone_plan(data, args):
    saved = write_outputs(args.out, data)
    if args.json:
        print_json(data)
    else:
        print("改写 %s：%s（%s 模式）" % (data.get("id"), data.get("status"), data.get("mode")))
        result = data.get("result") or {}
        for shot in result.get("shots") or []:
            print("  镜头 %s｜%s 秒｜%s" % (shot.get("index"), shot.get("seconds"), shot.get("role") or ""))
            print("    画面：%s" % shot.get("visual"))
            if shot.get("line"):
                print("    口播：%s" % shot.get("line"))
        generation = result.get("generation") or {}
        if generation:
            print("  出片建议参数：%s" % json.dumps(generation.get("suggested_parameters"), ensure_ascii=False))
            for note in generation.get("notes") or []:
                print("  注意：%s" % note)
        if data.get("error"):
            print("失败原因：%s" % data["error"].get("message"))
        if data.get("assistant_quota_remaining") is not None:
            print("  今日剩余改写次数：%s" % data["assistant_quota_remaining"])
        for path in saved:
            print("已保存：%s" % path)
    if data.get("status") == "failed":
        sys.exit(EXIT_TASK)


def cmd_render_plan(args):
    """把改写结果的 generation.input 交给视频模型出片（扣费，默认预览）。"""
    with open(args.plan, "r", encoding="utf-8") as handle:
        plan = json.load(handle)
    generation = (plan.get("result") or {}).get("generation") or plan.get("generation")
    if not generation:
        raise UsageError("文件里没有 result.generation，先用 clone-plan --out 保存改写结果")
    model = find_model(args.model)
    suggested = dict(generation.get("suggested_parameters") or {})
    user_params = dict(suggested)
    user_params.update(parse_params(args.param))
    final, problems = validate_params(model, user_params)
    gen_input = generation["input"]
    durations = gen_input.get("video_durations") or []
    problems += check_media(model, final, len(gen_input.get("images") or []), durations)
    if gen_input.get("videos") and not model.get("input", {}).get("videos", {}).get("max_count"):
        problems.append("替换元素模式要能接参考视频的模型，%s 不支持参考视频" % model["id"])
    if problems:
        raise UsageError("模型 %s 跟这份镜头表对不上（镜头表建议 %s）：\n  - %s\n"
                         "换一个支持这些时长 / 比例的视频模型；或者用 clone-plan --seconds 按模型支持的时长重写镜头表，"
                         "不要硬套（镜头秒数对不上会白花钱）"
                         % (model["id"], json.dumps(suggested, ensure_ascii=False), "\n  - ".join(problems)))
    send_params = request_params(model, user_params)
    body = {"model": model["id"], "input": gen_input, "parameters": send_params}
    credits = quote(model, final, durations)
    key = args.idempotency_key or stable_key("jgs", body, args.variant)
    if not args.yes:
        print("【未提交，预览】用 %s 出片，参数 %s，预计扣费 %s。确认后加 --yes。" % (
            model["id"], ", ".join("%s=%s" % kv for kv in final.items()), describe_price(credits)))
        if credits is None:
            print("⚠ 匹配不到价格：换一组参数或换模型。")
        return
    require_price(credits, args.allow_unpriced)
    task = request_json("POST", "/generations", body, idempotency_key=key)
    eprint("已提交 %s，%s" % (task.get("id"), describe_price(credits)))
    args.name = getattr(args, "name", None)
    finish_task(task, args)


def cmd_canvas(args):
    # 创建画布不保证幂等，所以不带幂等键、网络错误时不自动重试，避免建出重复画布
    board = request_json("POST", "/canvas/boards", {"title": args.title})
    revision = board.get("revision")
    url = board.get("board_url")
    failed = []
    for gen_id in args.generation:
        done = False
        for _ in range(4):
            try:
                result = request_json("POST", "/canvas/boards/%s/generations" % board["id"],
                                      {"generation_id": gen_id, "expected_revision": revision})
                revision = result.get("revision", revision)
                url = result.get("board_url") or url
                done = True
                break
            except ApiError as err:
                if err.code != "canvas_conflict":
                    eprint(err.describe())
                    break
                revision = request_json("GET", "/canvas/boards/%s" % board["id"]).get("revision")
        if not done:
            failed.append(gen_id)
    print("画布：%s" % (url or board.get("id")))
    if failed:
        print("这些任务没放进画布：%s（只能放已成功的任务；稍后可在网页里手动添加）" % "、".join(failed))
        sys.exit(EXIT_API)
    print("用同一个极光 AI 账号登录就能打开继续编辑。")


# ---------------------------------------------------------------- 入口

def add_wait_args(parser, default_timeout=2400):
    parser.add_argument("--wait", action="store_true", help="等待任务结束")
    parser.add_argument("--timeout", type=int, default=default_timeout, help="最长等待秒数")
    parser.add_argument("--interval", type=int, default=0, help="查询间隔秒数（默认图片 5、视频 12）")
    parser.add_argument("--download", help="成功后把结果下载到这个目录")


def build_parser():
    parser = argparse.ArgumentParser(prog="jiguang.py", description="极光 AI 图片 / 视频生成命令行")
    parser.add_argument("--json", action="store_true", help="输出 JSON（给程序读）")
    parser.add_argument("--version", action="version", version=VERSION)
    sub = parser.add_subparsers(dest="command")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="输出 JSON（给程序读）")

    p = sub.add_parser("set-key", parents=[common], help="保存 API Key（默认从标准输入读取）")
    p.add_argument("--key", help="直接传 Key（会留在终端历史，不推荐）")
    p.set_defaults(func=cmd_set_key)

    sub.add_parser("check", parents=[common], help="检查 Key 是否可用（不扣费）").set_defaults(func=cmd_check)

    p = sub.add_parser("models", parents=[common], help="列出可用模型和价格（不扣费）")
    p.add_argument("--type", choices=["image", "video"])
    p.add_argument("--search", help="按名称/描述筛选")
    p.set_defaults(func=cmd_models)

    p = sub.add_parser("model", parents=[common], help="查看一个模型的完整参数")
    p.add_argument("model_id")
    p.set_defaults(func=cmd_model)

    p = sub.add_parser("quote", parents=[common], help="按参数估算积分（不扣费）")
    p.add_argument("--model", required=True)
    p.add_argument("--param", action="append", help="名称=值，可重复")
    p.add_argument("--video-duration", action="append", help="参考视频秒数（算附加费）")
    p.set_defaults(func=cmd_quote)

    p = sub.add_parser("upload", parents=[common], help="上传本地图片/MP4，得到 asset_*")
    p.add_argument("files", nargs="+")
    p.set_defaults(func=cmd_upload)

    p = sub.add_parser("generate", parents=[common], help="出图 / 出视频（默认预览报价，加 --yes 提交）")
    p.add_argument("--model", required=True)
    p.add_argument("--prompt")
    p.add_argument("--prompt-file")
    p.add_argument("--image", action="append", help="参考图：网络链接、asset_* 或本地文件（提交时自动上传），可重复")
    p.add_argument("--video", action="append", help="参考视频：本地 MP4 或 asset_*，可重复")
    p.add_argument("--video-duration", action="append", help="参考视频秒数，与 --video 一一对应")
    p.add_argument("--param", action="append", help="模型参数 名称=值，可重复")
    p.add_argument("--variant", help="用户要同样的请求再出一版不同结果时填 2、3……（换幂等键）")
    p.add_argument("--idempotency-key")
    p.add_argument("--name", help="下载文件名前缀")
    p.add_argument("--yes", action="store_true", help="确认扣费并提交")
    p.add_argument("--allow-unpriced", action="store_true", help="匹配不到价格也提交（先告诉用户）")
    add_wait_args(p)
    p.set_defaults(func=cmd_generate)

    p = sub.add_parser("status", parents=[common], help="查询任务")
    p.add_argument("gen_id")
    p.add_argument("--name", help="下载文件名前缀")
    add_wait_args(p)
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("list", parents=[common], help="最近的任务")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--status")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("batch", parents=[common], help="批量出图/出视频（jobs.json，默认预览总价）")
    p.add_argument("jobs")
    p.add_argument("--yes", action="store_true")
    p.add_argument("--allow-unpriced", action="store_true")
    add_wait_args(p)
    p.set_defaults(func=cmd_batch)

    p = sub.add_parser("breakdown", parents=[common], help="爆款拆解（扣积分，默认预览）")
    p.add_argument("video", help="本地 MP4（≤20MB、≤60 秒）或 asset_*")
    p.add_argument("--name")
    p.add_argument("--yes", action="store_true")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--out", help="保存结果的路径前缀，生成 .json 和 .md")
    p.add_argument("--idempotency-key")
    p.set_defaults(func=cmd_breakdown)

    p = sub.add_parser("breakdown-get", parents=[common], help="查询爆款拆解")
    p.add_argument("breakdown_id")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--out")
    p.set_defaults(func=cmd_breakdown_get)

    sub.add_parser("breakdowns", parents=[common], help="最近 50 条爆款拆解").set_defaults(func=cmd_breakdowns)

    p = sub.add_parser("clone-plan", parents=[common], help="照着拆解给自己的商品写镜头表（不扣积分，占每日改写次数）")
    p.add_argument("--breakdown", required=True, help="brk_*")
    p.add_argument("--product-name", required=True)
    p.add_argument("--selling-points", help="卖点，一行一个；只会用这些")
    p.add_argument("--selling-points-file")
    p.add_argument("--mode", choices=["structure", "replace"])
    p.add_argument("--strength", choices=["conservative", "balanced", "bold"])
    p.add_argument("--language", choices=["en", "es", "pt", "id", "ms", "vi", "th", "ja", "zh"])
    p.add_argument("--seconds", type=int)
    p.add_argument("--product-image", action="append")
    p.add_argument("--person-image", action="append")
    p.add_argument("--no-face", action="store_true")
    p.add_argument("--instruction")
    p.add_argument("--setting")
    p.add_argument("--shot-index", type=int)
    p.add_argument("--current-file", help="上一版改写结果（json），在它基础上改")
    p.add_argument("--source-video", help="replace 模式：剪短后的参考视频（本地 MP4 或 asset_*）")
    p.add_argument("--source-video-seconds", type=float)
    p.add_argument("--variant")
    p.add_argument("--idempotency-key")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--out", help="保存结果的路径前缀（.json）")
    p.set_defaults(func=cmd_clone_plan)

    p = sub.add_parser("clone-plan-get", parents=[common], help="查询改写结果")
    p.add_argument("plan_id")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--out")
    p.set_defaults(func=cmd_clone_plan_get)

    p = sub.add_parser("render-plan", parents=[common], help="用改写结果出片（扣费，默认预览）")
    p.add_argument("plan", help="clone-plan --out 保存的 json")
    p.add_argument("--model", required=True)
    p.add_argument("--param", action="append")
    p.add_argument("--variant")
    p.add_argument("--idempotency-key")
    p.add_argument("--name", help="下载文件名前缀")
    p.add_argument("--yes", action="store_true")
    p.add_argument("--allow-unpriced", action="store_true")
    add_wait_args(p)
    p.set_defaults(func=cmd_render_plan)

    p = sub.add_parser("canvas", parents=[common], help="新建画布并放入成功的任务")
    p.add_argument("--title", required=True)
    p.add_argument("--generation", action="append", required=True, help="gen_*，可重复")
    p.set_defaults(func=cmd_canvas)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 0
    try:
        args.func(args)
    except ApiError as err:
        eprint(err.describe())
        return EXIT_API
    except UsageError as err:
        eprint(str(err))
        return EXIT_USAGE
    except KeyboardInterrupt:
        eprint("已中断。已提交的任务不会被取消，可用 list / status 查询，原样重跑同一条命令不会重复扣费。")
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
