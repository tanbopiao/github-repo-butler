---
name: github-repo-butler
short_description: GitHub 仓库发布与代管技能：建仓一条龙、发布即配套、限流应对、推送前安全自查，把仓库运营经验收拢为可自主执行的流程。
---

# GitHub 仓库管家（github-repo-butler）

## 定位
把 GitHub 仓库运营的实战经验收拢为一个可自主执行的流程：用户说「发个仓」「把这个作品挂上去」「仓库维护一下」，按本技能的边界自主跑完全程，不逐次请示；只有命中确认边界时才停下来问。

## 底层能力
- 所有 API 调用走 GitHub REST API（`https://api.github.com`），git 操作走 HTTPS。
- 凭据：从环境变量 `GITHUB_TOKEN` 读取（需 repo 全量权限的经典令牌或 fine-grained 等效令牌）。令牌不进命令行参数、URL、日志或任何持久化文件；如需写入 remote URL，push 成功后立刻 `git remote set-url` 还原为无令牌形式。

## 自主执行区（不请示）
1. **发布即配套**：新仓库发布后直接执行——设置 homepage、设 6–10 个话题标签（`PUT /repos/<owner>/<repo>/topics`）、核对 README 渲染、部署前后拉基线并 curl 实测 200、登记台账。
2. **既有仓库例行维护**：README/话题/homepage 修正、社区标准件补齐（.gitignore/SECURITY/CONTRIBUTING/CODE_OF_CONDUCT）、健康度自查。
3. **限流应对**：建仓（`POST /user/repos`）触发 403 次级限流时静默等待 25–40 分钟，之后每窗口约 2 个、间隔 15 分钟逐个建；不连续重试。git push（HTTPS）不受该限流影响。
4. **多会话并行纪律**：转正类推送前必须先 `git fetch` 远端核对提交历史，发现远端已有他线提交时以远端为准（`git reset --hard origin/main` ＋ `git clean`），不得覆盖。

## 确认边界（逐次问用户）
- 删除仓库、改仓库名、转私有等不可逆或可见性变更。
- README 或页面内容涉及新的对外表述口径、敏感信息。
- 新增对外发布渠道或新平台账号操作。

## 安全红线（任何情况下不越）
1. 凭据只从环境变量或 600 权限的本地凭据文件读取，不进命令行参数、URL、日志、记忆、产物。
2. 推送前 `git status` 核对：无密钥文件、无数据目录、无内部文档指涉。点火/运行测试一律在仓库目录外的临时目录跑，避免运行时生成的密钥被 `git add -A` 扫进公开仓。
3. 任何「读 API 再写文件」的脚本，写前校验内容不是 JSON 转储（如 `content.lstrip().startswith('{"name"')` 检查）——批量操作曾把 API 响应 JSON 原样写进 README 的事故教训。
4. 公开仓内容不含内部标识、服务器路径、注册表文件名；脱敏后先本地验证再推。打包前用 `scripts/pack_check.py` 自查。

## 交付与留痕
- 每次自主执行后：公网核验（页面/raw 均 200）、台账登记。
- 异常（限流超时、核验不过、发现疑似泄露）立即报告，不带病推进。

## 自测
在技能包目录运行：

```bash
python3 scripts/pack_check.py --self-test
```

全部通过（输出 `SELF-TEST PASS`）即代表校验逻辑可用；对外分发前再跑一次 `python3 scripts/pack_check.py <目录>` 做私有路径残留扫描。
