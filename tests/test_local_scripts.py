"""本地图片脚本测试：audit_images.py、check_main_image.py。没装 Pillow / numpy 时自动跳过。"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")

try:
    from PIL import Image, ImageDraw
except ImportError:  # pragma: no cover
    Image = None

try:
    import numpy  # noqa: F401
    HAS_NUMPY = True
except ImportError:  # pragma: no cover
    HAS_NUMPY = False


def product(path, size, background, fill):
    """画一张「商品」图：背景色 + 居中的绿色圆角柱体，fill 是商品高度占比。"""
    image = Image.new("RGB", size, background)
    draw = ImageDraw.Draw(image)
    width, height = size
    product_h = int(height * fill)
    product_w = int(product_h * 0.4)
    x0, y0 = (width - product_w) // 2, (height - product_h) // 2
    draw.rounded_rectangle([x0, y0, x0 + product_w, y0 + product_h], radius=30, fill=(120, 150, 130))
    image.save(path)


@unittest.skipIf(Image is None, "需要 Pillow")
class AuditImages(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, True)

    def run_audit(self, *args):
        proc = subprocess.run([sys.executable, os.path.join(SCRIPTS, "audit_images.py")] + list(args),
                              capture_output=True, text=True, timeout=60)
        return proc

    def test_good_main_image_passes_amazon(self):
        product(os.path.join(self.dir, "01-main.jpg"), (1600, 1600), (255, 255, 255), 0.88)
        proc = self.run_audit(self.dir, "--platform", "amazon", "--json")
        data = json.loads(proc.stdout)
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertTrue(data["passed"])
        self.assertIn("以各平台卖家后台", data["disclaimer"])

    def test_small_grey_main_image_fails(self):
        product(os.path.join(self.dir, "01-main.jpg"), (800, 800), (230, 230, 230), 0.5)
        proc = self.run_audit(self.dir, "--platform", "amazon", "--json")
        data = json.loads(proc.stdout)
        self.assertEqual(proc.returncode, 1)
        fails = " ".join(c["rule"] for c in data["images"][0]["checks"] if c["level"] == "fail")
        warns = " ".join(c["rule"] for c in data["images"][0]["checks"] if c["level"] == "warn")
        self.assertIn("纯白", fails)
        self.assertIn("1000", warns)  # 不到 1000px 只是不能放大，不算不合格

    def test_light_product_and_hidden_files(self):
        # 米色商品在白底上也要量得出占比；macOS 的 ._ 隐藏文件不能被当成主图
        product(os.path.join(self.dir, "01-main.jpg"), (1600, 1600), (255, 255, 255), 0.88)
        image = Image.open(os.path.join(self.dir, "01-main.jpg"))
        beige = Image.new("RGB", image.size, (255, 255, 255))
        ImageDraw.Draw(beige).rectangle([600, 96, 1000, 1504], fill=(255, 250, 190))
        beige.save(os.path.join(self.dir, "01-main.jpg"))
        with open(os.path.join(self.dir, "._01-main.jpg"), "wb") as handle:
            handle.write(b"not an image")
        data = json.loads(self.run_audit(self.dir, "--platform", "amazon", "--json").stdout)
        self.assertEqual(len(data["images"]), 1)
        self.assertGreater(data["images"][0]["fill_long"], 0.85)
        self.assertTrue(data["passed"])

    def test_transparent_main_fails_and_usage_errors_exit_2(self):
        image = Image.new("RGBA", (1600, 1600), (0, 0, 0, 0))
        ImageDraw.Draw(image).rectangle([600, 96, 1000, 1504], fill=(120, 150, 130, 255))
        image.save(os.path.join(self.dir, "main.png"))
        proc = self.run_audit(self.dir, "--platform", "amazon")
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(self.run_audit(self.dir, "--main", "main.png").returncode, 2)

    def test_tiktok_shop_square_and_count(self):
        for index in range(10):
            product(os.path.join(self.dir, "%02d.jpg" % index), (1000, 1000), (255, 255, 255), 0.85)
        product(os.path.join(self.dir, "99-tall.jpg"), (900, 1600), (255, 255, 255), 0.85)
        data = json.loads(self.run_audit(self.dir, "--platform", "tiktok-shop", "--json").stdout)
        self.assertFalse(data["passed"])
        self.assertTrue(any("9" in c["rule"] for c in data["batch"]))
        tall = [i for i in data["images"] if i["file"].endswith("99-tall.jpg")][0]
        self.assertTrue(any(c["level"] == "fail" for c in tall["checks"]))


@unittest.skipIf(Image is None or not HAS_NUMPY, "需要 Pillow 和 numpy")
class CheckMainImage(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, True)

    def test_pass_and_fix(self):
        good = os.path.join(self.dir, "good.png")
        bad = os.path.join(self.dir, "bad.png")
        fixed = os.path.join(self.dir, "fixed.png")
        product(good, (1600, 1600), (255, 255, 255), 0.88)
        product(bad, (1600, 1600), (250, 250, 250), 0.6)
        script = os.path.join(SCRIPTS, "check_main_image.py")
        result = json.loads(subprocess.run([sys.executable, script, good, "--json"], capture_output=True, text=True).stdout)
        self.assertTrue(result["pass"])
        subprocess.run([sys.executable, script, bad, "--fix", fixed], capture_output=True, text=True)
        self.assertTrue(os.path.isfile(fixed))
        again = json.loads(subprocess.run([sys.executable, script, fixed, "--json"], capture_output=True, text=True).stdout)
        self.assertTrue(again["white_background"]["pass"])
        self.assertTrue(again["coverage"]["pass"])


if __name__ == "__main__":
    unittest.main()
