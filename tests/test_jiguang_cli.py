"""scripts/jiguang.py 的行为测试：全部打本地模拟接口，不访问真实服务、不扣费。

运行：python3 -m unittest discover -s tests -v
"""
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CLI = os.path.join(ROOT, "scripts", "jiguang.py")
sys.path.insert(0, HERE)

from mock_server import MockServer  # noqa: E402


class CliTestCase(unittest.TestCase):
    def setUp(self):
        self.server = MockServer().__enter__()
        self.home = tempfile.mkdtemp()
        self.work = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.home, True)
        self.addCleanup(shutil.rmtree, self.work, True)

    def tearDown(self):
        self.server.__exit__(None, None, None)

    def run_cli(self, *args, key="test-key", stdin=None, check=True):
        env = dict(os.environ)
        env.pop("AI_MEDIA_API_KEY", None)
        env.update({"HOME": self.home, "JIGUANG_BASE_URL": self.server.base})
        if key:
            env["JIGUANG_API_KEY"] = key
        else:
            env.pop("JIGUANG_API_KEY", None)
        proc = subprocess.run([sys.executable, CLI] + list(args), cwd=self.work, env=env, input=stdin,
                              capture_output=True, text=True, timeout=60)
        if check and proc.returncode != 0:
            self.fail("命令失败 %s\nstdout:%s\nstderr:%s" % (args, proc.stdout, proc.stderr))
        return proc

    def write(self, name, content):
        path = os.path.join(self.work, name)
        mode = "wb" if isinstance(content, bytes) else "w"
        with open(path, mode) as handle:
            handle.write(content)
        return path


class ModelsAndQuote(CliTestCase):
    def test_models_filter_and_json(self):
        out = self.run_cli("models", "--type", "video").stdout
        self.assertIn("test-video", out)
        self.assertNotIn("test-image", out)
        rows = json.loads(self.run_cli("models", "--json").stdout)
        self.assertEqual({r["id"] for r in rows}, {"test-image", "test-multi", "test-fixed-video", "test-omni", "test-video"})

    def test_quote_rules_multiplier_and_reference_video(self):
        q = json.loads(self.run_cli("quote", "--json", "--model", "test-image", "--param", "resolution=4K").stdout)
        self.assertEqual(q["credits"], 0.12)
        q = json.loads(self.run_cli("quote", "--json", "--model", "test-multi", "--param", "output_count=3").stdout)
        self.assertAlmostEqual(q["credits"], 0.6)
        q = json.loads(self.run_cli("quote", "--json", "--model", "test-video", "--param", "duration=5",
                                    "--video-duration", "3.2").stdout)
        # 2 + ceil(3.2)=4 秒 × 0.5 + 每次 1
        self.assertEqual(q["credits"], 5)

    def test_quote_flags_unsupported_combination(self):
        q = json.loads(self.run_cli("quote", "--json", "--model", "test-video", "--param", "duration=10",
                                    "--param", "aspect_ratio=16:9").stdout)
        self.assertTrue(any("组合" in p for p in q["problems"]))

    def test_missing_key_explains_where_to_get_one(self):
        proc = self.run_cli("models", key=None, check=False)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("/developer", proc.stderr)


class Generate(CliTestCase):
    def test_preview_never_submits(self):
        out = self.run_cli("generate", "--model", "test-image", "--prompt", "白底主图").stdout
        self.assertIn("未提交", out)
        self.assertIn("0.06", out)
        self.assertEqual(self.server.posts("/generations"), [])

    def test_submit_wait_download(self):
        out_dir = os.path.join(self.work, "out")
        proc = self.run_cli("generate", "--model", "test-image", "--prompt", "白底主图",
                            "--image", "https://img.test/p.jpg", "--param", "aspect_ratio=3:4",
                            "--yes", "--wait", "--interval", "1", "--download", out_dir, "--name", "main")
        posts = self.server.posts("/generations")
        self.assertEqual(len(posts), 1)
        headers, body = posts[0][2], posts[0][3]
        self.assertTrue(headers.get("Idempotency-Key", "").startswith("jgs-"))
        self.assertEqual(body["input"]["images"], ["https://img.test/p.jpg"])
        # 默认参数写全，保证写不写默认值都是同一个请求、同一个幂等键
        self.assertEqual(body["parameters"], {"aspect_ratio": "3:4", "resolution": "1K"})
        self.assertTrue(os.path.isfile(os.path.join(out_dir, "main.png")))
        self.assertIn("succeeded", proc.stdout)

    def test_same_command_reuses_key_and_variant_changes_it(self):
        args = ["generate", "--model", "test-image", "--prompt", "同一个提示词", "--yes"]
        self.run_cli(*args)
        second = self.run_cli(*args)
        self.assertIn("没有重复扣费", second.stderr)
        self.run_cli(*(args + ["--variant", "2"]))
        keys = [r[2]["Idempotency-Key"] for r in self.server.posts("/generations")]
        self.assertEqual(keys[0], keys[1])
        self.assertNotEqual(keys[0], keys[2])
        self.assertEqual(len(self.server.state.generations), 2)

    def test_local_image_uploaded_once_then_cached(self):
        image = self.write("p.png", b"\x89PNG fake image bytes")
        self.run_cli("generate", "--model", "test-image", "--prompt", "a", "--image", image, "--yes")
        self.run_cli("generate", "--model", "test-image", "--prompt", "b", "--image", image, "--yes")
        self.assertEqual(len(self.server.posts("/uploads")), 1)
        puts = [r for r in self.server.state.requests if r[0] == "PUT"]
        self.assertEqual(len(puts), 1)
        self.assertEqual(puts[0][2].get("X-Test"), "1")
        bodies = [r[3] for r in self.server.posts("/generations")]
        self.assertTrue(all(b["input"]["images"][0].startswith("asset_") for b in bodies))

    def test_preview_checks_local_file_but_does_not_upload(self):
        image = self.write("p.png", b"\x89PNG fake image bytes")
        out = self.run_cli("generate", "--model", "test-image", "--prompt", "a", "--image", image).stdout
        self.assertIn("提交时才上传", out)
        self.assertEqual(self.server.posts("/uploads"), [])
        proc = self.run_cli("generate", "--model", "test-image", "--prompt", "a", "--image", "missing.png",
                            check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("找不到文件", proc.stderr)

    def test_retries_busy_with_same_key(self):
        self.server.state.fail_next = [(429, "rate_limit_exceeded", 0)]
        self.run_cli("generate", "--model", "test-image", "--prompt", "重试", "--yes")
        posts = self.server.posts("/generations")
        self.assertEqual(len(posts), 2)
        self.assertEqual(posts[0][2]["Idempotency-Key"], posts[1][2]["Idempotency-Key"])
        self.assertEqual(len(self.server.state.generations), 1)

    def test_invalid_parameters_rejected_locally(self):
        proc = self.run_cli("generate", "--model", "test-image", "--prompt", "x", "--param", "aspect_ratio=5:4",
                            "--yes", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("5:4", proc.stderr)
        self.assertEqual(self.server.posts("/generations"), [])

    def test_too_many_reference_images_rejected(self):
        proc = self.run_cli("generate", "--model", "test-image", "--prompt", "x", "--image", "https://a/1.jpg",
                            "--image", "https://a/2.jpg", "--image", "https://a/3.jpg", "--yes", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("最多 2 张", proc.stderr)

    def test_failed_task_exit_code_and_reason(self):
        self.server.state.task_outcome = "failed"
        proc = self.run_cli("generate", "--model", "test-image", "--prompt", "x", "--yes", "--wait",
                            "--interval", "1", check=False)
        self.assertEqual(proc.returncode, 3)
        self.assertIn("内容审核未通过", proc.stdout)

    def test_reference_video_upload_and_durations(self):
        video = self.write("ref.mp4", b"fake mp4")
        self.run_cli("generate", "--model", "test-video", "--prompt", "镜头", "--video", video,
                     "--video-duration", "4.5", "--yes")
        body = self.server.posts("/generations")[0][3]
        self.assertTrue(body["input"]["videos"][0].startswith("asset_"))
        self.assertEqual(body["input"]["video_durations"], [4.5])

    def test_prompt_byte_limit(self):
        prompt = self.write("long.txt", "字" * 1000)  # 3000 字节 > 2000
        proc = self.run_cli("generate", "--model", "test-image", "--prompt-file", prompt, check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("字节", proc.stderr)


class MoneySafety(CliTestCase):
    """独立复查抓出的重复扣费 / 未确认扣费场景。"""

    def test_lost_upload_cache_never_creates_second_task(self):
        # 让 ~/.cache 不可写：每次都会重新上传、拿到新 asset，但幂等键按文件内容算，不会建第二个任务
        with open(os.path.join(self.home, ".cache"), "w") as handle:
            handle.write("not a dir")
        image = self.write("p.png", b"\x89PNG same bytes")
        args = ["generate", "--model", "test-image", "--prompt", "白底", "--image", image, "--yes"]
        first = self.run_cli(*args)
        self.assertIn("上传缓存写不进", first.stderr)
        second = self.run_cli(*args, check=False)
        self.assertEqual(len(self.server.posts("/uploads")), 2)
        self.assertEqual(len(self.server.state.generations), 1)
        keys = {r[2]["Idempotency-Key"] for r in self.server.posts("/generations")}
        self.assertEqual(len(keys), 1)
        self.assertEqual(second.returncode, 2)
        self.assertIn("list", second.stderr)
        self.assertNotIn("加 --variant 换", second.stderr)

    def test_writing_default_param_explicitly_keeps_same_task(self):
        self.run_cli("generate", "--model", "test-image", "--prompt", "同一个", "--yes")
        again = self.run_cli("generate", "--model", "test-image", "--prompt", "同一个", "--param", "resolution=1K", "--yes")
        self.assertIn("没有重复扣费", again.stderr)
        self.assertEqual(len(self.server.state.generations), 1)

    def test_in_progress_and_5xx_retried_with_same_key(self):
        self.server.state.fail_next = [(409, "idempotency_in_progress", 0), (502, "bad_gateway", 0)]
        self.run_cli("generate", "--model", "test-image", "--prompt", "重试", "--yes")
        posts = self.server.posts("/generations")
        self.assertEqual(len(posts), 3)
        self.assertEqual(len({p[2]["Idempotency-Key"] for p in posts}), 1)
        self.assertEqual(len(self.server.state.generations), 1)

    def test_non_retryable_429_not_retried(self):
        self.server.state.fail_next = [(429, "concurrency_limit_exceeded", 0)]
        proc = self.run_cli("generate", "--model", "test-image", "--prompt", "x", "--yes", check=False)
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(len(self.server.posts("/generations")), 1)

    def test_unpriced_requires_explicit_flag(self):
        args = ["generate", "--model", "test-image", "--prompt", "x", "--param", "resolution=2K"]
        preview = self.run_cli(*args).stdout
        self.assertIn("匹配不到价格", preview)
        proc = self.run_cli(*(args + ["--yes"]), check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertEqual(self.server.posts("/generations"), [])
        self.run_cli(*(args + ["--yes", "--allow-unpriced"]))
        self.assertEqual(len(self.server.posts("/generations")), 1)

    def test_batch_identical_jobs_rejected(self):
        jobs = self.write("same.json", json.dumps([
            {"name": "a", "model": "test-image", "prompt": "同款"},
            {"name": "b", "model": "test-image", "prompt": "同款"},
        ], ensure_ascii=False))
        proc = self.run_cli("batch", jobs, check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("variant", proc.stderr)
        ok = self.write("variants.json", json.dumps([
            {"name": "a", "model": "test-image", "prompt": "同款"},
            {"name": "b", "model": "test-image", "prompt": "同款", "variant": 2},
        ], ensure_ascii=False))
        self.run_cli("batch", ok, "--yes")
        self.assertEqual(len(self.server.state.generations), 2)

    def test_batch_uploads_each_job_right_before_submitting(self):
        img1 = self.write("1.png", b"\x89PNG one")
        img2 = self.write("2.png", b"\x89PNG two")
        jobs = self.write("j.json", json.dumps([
            {"name": "a", "model": "test-image", "prompt": "1", "images": ["1.png"]},
            {"name": "b", "model": "test-image", "prompt": "2", "images": ["2.png"]},
        ]))
        self.run_cli("batch", jobs, "--yes")
        order = [r[1] for r in self.server.state.requests if r[0] == "POST"]
        self.assertEqual(order, ["/api/v1/uploads", "/api/v1/generations", "/api/v1/uploads", "/api/v1/generations"])
        self.assertTrue(img1 and img2)

    def test_render_plan_rejects_fixed_duration_mismatch(self):
        plan = self.write("plan.json", json.dumps({"result": {"generation": {
            "input": {"prompt": "p"}, "suggested_parameters": {"duration": 10, "aspect_ratio": "9:16"}}}}))
        proc = self.run_cli("render-plan", plan, "--model", "test-fixed-video", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("固定为 8", proc.stderr)
        proc = self.run_cli("render-plan", plan, "--model", "test-video", "--param", "nonsense=1", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("nonsense", proc.stderr)

    def test_mode_specific_image_limits(self):
        proc = self.run_cli("generate", "--model", "test-omni", "--prompt", "x", "--param", "mode=text-to-video",
                            "--image", "https://img.test/a.jpg", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("text-to-video", proc.stderr)
        proc = self.run_cli("generate", "--model", "test-omni", "--prompt", "x", "--param", "mode=first-frame",
                            check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("至少要 1 张", proc.stderr)

    def test_reference_video_limits(self):
        video = self.write("long.mp4", b"fake")
        proc = self.run_cli("generate", "--model", "test-video", "--prompt", "x", "--video", video,
                            "--video-duration", "12", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("最长 10 秒", proc.stderr)
        self.assertEqual(self.server.posts("/uploads"), [])

    def test_api_redirect_not_followed(self):
        self.server.state.redirect_models = True
        proc = self.run_cli("models", check=False)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("跳转", proc.stderr)
        self.assertFalse(any(r[1].startswith("/files/") for r in self.server.state.requests))

    def test_breakdown_key_survives_lost_cache(self):
        with open(os.path.join(self.home, ".cache"), "w") as handle:
            handle.write("x")
        video = self.write("viral.mp4", b"fake mp4")
        self.run_cli("breakdown", video, "--yes")
        self.run_cli("breakdown", video, "--yes", check=False)
        keys = {r[2]["Idempotency-Key"] for r in self.server.posts("/breakdowns")}
        self.assertEqual(len(keys), 1)


class Batch(CliTestCase):
    def jobs(self):
        return self.write("jobs.json", json.dumps([
            {"name": "main", "model": "test-image", "prompt": "白底", "params": {"resolution": "4K"}},
            {"name": "scene", "model": "test-image", "prompt": "场景", "images": ["https://img.test/p.jpg"]},
        ], ensure_ascii=False))

    def test_preview_total(self):
        out = self.run_cli("batch", self.jobs()).stdout
        self.assertIn("共 2 个任务", out)
        self.assertIn("0.18", out)
        self.assertEqual(self.server.posts("/generations"), [])

    def test_submit_and_download(self):
        out_dir = os.path.join(self.work, "set")
        self.run_cli("batch", self.jobs(), "--yes", "--wait", "--interval", "1", "--download", out_dir)
        self.assertEqual(len(self.server.posts("/generations")), 2)
        self.assertEqual(sorted(os.listdir(out_dir)), ["main.png", "manifest.json", "scene.png"])


    def test_paths_relative_to_jobs_file_and_manifest(self):
        sub = os.path.join(self.work, "plan")
        os.makedirs(sub)
        with open(os.path.join(sub, "cup.png"), "wb") as handle:
            handle.write(b"\x89PNG fake")
        with open(os.path.join(sub, "jobs.json"), "w") as handle:
            json.dump([{"name": "white", "model": "test-image", "prompt": "白底", "images": ["cup.png"]}], handle)
        preview = self.run_cli("batch", os.path.join(sub, "jobs.json")).stdout
        self.assertIn("共 1 个任务", preview)
        self.assertEqual(self.server.posts("/uploads"), [])
        out_dir = os.path.join(self.work, "out")
        self.run_cli("batch", os.path.join(sub, "jobs.json"), "--yes", "--wait", "--interval", "1",
                     "--download", out_dir)
        self.assertEqual(len(self.server.posts("/uploads")), 1)
        with open(os.path.join(out_dir, "manifest.json")) as handle:
            manifest = json.load(handle)
        self.assertEqual(manifest[0]["name"], "white")
        self.assertTrue(manifest[0]["saved_files"][0].endswith("white.png"))

    def test_duplicate_names_rejected(self):
        jobs = self.write("dup.json", json.dumps([{"name": "a", "model": "test-image", "prompt": "1"},
                                                  {"name": "a", "model": "test-image", "prompt": "2"}]))
        proc = self.run_cli("batch", jobs, check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("重复", proc.stderr)

    def test_submit_without_wait_is_not_an_error(self):
        jobs = self.write("one.json", json.dumps([{"name": "a", "model": "test-image", "prompt": "1"}]))
        proc = self.run_cli("batch", jobs, "--yes")
        self.assertIn("status", proc.stdout)


class ViralFlow(CliTestCase):
    def test_breakdown_preview_does_not_upload(self):
        video = self.write("viral.mp4", b"fake mp4")
        out = self.run_cli("breakdown", video).stdout
        self.assertIn("0.38", out)
        self.assertEqual(self.server.posts("/uploads"), [])
        self.assertEqual(self.server.posts("/breakdowns"), [])

    def test_breakdown_submit_wait_and_save(self):
        video = self.write("viral.mp4", b"fake mp4")
        prefix = os.path.join(self.work, "out", "brk")
        out = self.run_cli("breakdown", video, "--name", "爆款A", "--yes", "--wait", "--out", prefix).stdout
        body = self.server.posts("/breakdowns")[0][3]
        self.assertTrue(body["video"].startswith("asset_"))
        self.assertEqual(body["name"], "爆款A")
        self.assertIn("痛点提问", out)
        self.assertTrue(os.path.isfile(prefix + ".md"))
        self.assertTrue(os.path.isfile(prefix + ".json"))

    def test_breakdown_rejects_non_mp4(self):
        video = self.write("viral.mov", b"x")
        proc = self.run_cli("breakdown", video, "--yes", check=False)
        self.assertEqual(proc.returncode, 4)

    def test_clone_plan_body_and_render_plan(self):
        sp = self.write("sp.txt", "316 不锈钢\n保冷 12 小时")
        prefix = os.path.join(self.work, "plan")
        self.run_cli("clone-plan", "--breakdown", "brk_12", "--product-name", "保温杯", "--selling-points-file", sp,
                     "--language", "zh", "--seconds", "10", "--strength", "conservative",
                     "--product-image", "https://img.test/cup.jpg", "--wait", "--out", prefix)
        body = self.server.posts("/clone-plans")[0][3]
        self.assertEqual(body["selling_points"], "316 不锈钢\n保冷 12 小时")
        self.assertEqual(body["strength"], "conservative")
        self.assertEqual(body["seconds"], 10)
        self.assertEqual(body["product_images"], ["https://img.test/cup.jpg"])
        # 在上一版基础上改：current 只带 seconds / visual / line
        self.run_cli("clone-plan", "--breakdown", "brk_12", "--product-name", "保温杯", "--current-file",
                     prefix + ".json", "--instruction", "开头更有冲击力")
        revised = self.server.posts("/clone-plans")[1][3]
        self.assertEqual(revised["current"][0], {"seconds": 5, "visual": "手拿杯子", "line": "Hi"})
        # 只改一个镜头：自动带上一版的 setting
        self.run_cli("clone-plan", "--breakdown", "brk_12", "--product-name", "保温杯", "--current-file",
                     prefix + ".json", "--instruction", "换成户外", "--shot-index", "1")
        single = self.server.posts("/clone-plans")[2][3]
        self.assertEqual(single["setting"], "厨房")
        self.assertEqual(single["shot_index"], 1)
        # 出片：预览不提交；提交时用改写给的 input 和参数
        preview = self.run_cli("render-plan", prefix + ".json", "--model", "test-video").stdout
        self.assertIn("未提交", preview)
        self.assertEqual(self.server.posts("/generations"), [])
        self.run_cli("render-plan", prefix + ".json", "--model", "test-video", "--yes")
        gen = self.server.posts("/generations")[0][3]
        self.assertEqual(gen["input"]["prompt"], "镜头脚本")
        self.assertEqual(gen["parameters"], {"duration": 10, "aspect_ratio": "9:16"})

    def test_render_plan_rejects_unsupported_duration(self):
        plan = self.write("plan.json", json.dumps({"result": {"generation": {
            "input": {"prompt": "p"}, "suggested_parameters": {"duration": 15, "aspect_ratio": "9:16"}}}}))
        proc = self.run_cli("render-plan", plan, "--model", "test-video", check=False)
        self.assertEqual(proc.returncode, 4)
        self.assertIn("duration=15", proc.stderr)


class KeyAndCanvas(CliTestCase):
    def test_set_key_from_stdin(self):
        proc = self.run_cli("set-key", key=None, stdin="test-key\n")
        self.assertIn("已保存", proc.stdout)
        path = os.path.join(self.home, ".config", "jiguang", "api_key")
        with open(path) as handle:
            self.assertEqual(handle.read().strip(), "test-key")
        self.assertEqual(stat.S_IMODE(os.stat(path).st_mode), 0o600)
        # 之后不设环境变量也能用
        self.assertIn("test-image", self.run_cli("models", key=None).stdout)

    def test_set_key_rejects_bad_key_without_saving(self):
        proc = self.run_cli("set-key", key=None, stdin="wrong\n", check=False)
        self.assertEqual(proc.returncode, 2)
        self.assertFalse(os.path.exists(os.path.join(self.home, ".config", "jiguang", "api_key")))

    def test_canvas_import(self):
        out = self.run_cli("canvas", "--title", "主图", "--generation", "gen_000000000001").stdout
        self.assertIn("https://canvas.test/", out)
        create = self.server.posts("/canvas/boards")[0]
        self.assertNotIn("Idempotency-Key", create[2])

    def test_canvas_import_failure_is_reported(self):
        self.server.state.canvas_always_conflict = True
        proc = self.run_cli("canvas", "--title", "主图", "--generation", "gen_000000000001", check=False)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("没放进画布", proc.stdout)


if __name__ == "__main__":
    unittest.main()
