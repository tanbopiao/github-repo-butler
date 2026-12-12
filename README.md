# github-repo-butler · GitHub 仓库管家

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
把 GitHub 仓库运营的实战经验收拢为一个可自主执行的技能流程：建仓发布一条龙、发布即配套、例行维护、限流应对、推送前安全自查。

## 它管什么

- **发布即配套**：新仓库发布后自动补齐 homepage、话题标签、README 渲染核验、公网可达性检查与台账登记。
- **例行维护**：README/话题/homepage 修正、社区标准件补齐（.gitignore / SECURITY / CONTRIBUTING / CODE_OF_CONDUCT）、健康度自查。
- **限流应对**：建仓触发次级限流时静默等待 25–40 分钟再逐个建，不连续重试。
- **多会话并行纪律**：推送前先 fetch 远端核对提交历史，发现他线提交以远端为准，不覆盖。

## 安全红线（内置）

1. 凭据只走环境变量 `GITHUB_TOKEN`，不进命令行参数、URL、日志或产物。
2. 推送前 `git status` 核对无密钥文件；运行测试在仓库目录外执行。
3. 「读 API 再写文件」前校验内容不是 JSON 转储（批量操作写坏 README 的事故教训）。
4. 公开内容不含内部标识与服务器路径；分发前用 `scripts/pack_check.py` 自查。

## 用法

把本目录作为技能包安装（含 `SKILL.md`），或在对话中直接引用本技能。分发前自检：

```bash
python3 scripts/pack_check.py --self-test   # 内置自测
python3 scripts/pack_check.py <目录>        # 私有路径/凭据残留扫描
```

## 许可

MIT

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is github-repo-butler?**
github-repo-butler · GitHub 仓库管家 (github-repo-butler) — 把 GitHub 仓库运营的实战经验收拢为一个可自主执行的技能流程：建仓发布一条龙、发布即配套、例行维护、限流应对、推送前安全自查。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
