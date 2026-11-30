# 参与贡献

欢迎提 PR：新的电商场景模板、平台规格（请附官方链接）、更好的钩子 / 分镜 / 提示词、脚本修复。

1. 照 [docs/skill-conventions.md](docs/skill-conventions.md) 写 skill：每个 skill 自包含，`skills/<名字>/SKILL.md` + 可选 `references/`。
2. 改了根目录 `scripts/` 后运行 `python3 tools/sync_scripts.py` 同步到各 skill；新 skill 要在 `tools/sync_scripts.py` 和 `.claude-plugin/marketplace.json` 里登记。
3. 提交前跑测试：`python3 -m unittest discover -s tests -v`（全部打本地模拟接口，不会扣费）。
4. 改编别人的内容，只接受 MIT / Apache-2.0 等允许再分发的许可证，并在该 skill 的「致谢」和 `THIRD_PARTY_NOTICES.md` 里写明。
5. 不要在仓库里放任何 API Key、第三方中转站或返利链接。
