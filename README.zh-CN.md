# nmllang.github.io

[English](README.md) | 简体中文

`nml-lang.org` 门户仓库。构建脚本把 `content/` 下的中英文 Markdown 渲染为静态首页，发布到 GitHub Pages；样式与脚本来自 `nml-site-kit`，不启用 Jekyll。

## 目录约定

- `content/`：首页源文件；`index.md` 为中文首页，`en/index.md` 为英文首页，`CNAME` 提供自定义域名。
- `templates/base.html`：共享页面骨架。
- `scripts/build.py`：构建入口，输出 `dist/`。
- `scripts/build_test.py`：构建单元测试。
- `site-kit/`：从同级 `nml-site-kit/` 复制而来，属于生成目录，不提交。

## 同步 site-kit

`nml-site-kit/` 是本仓的同级独立仓库。首次构建或工具包更新后，在本仓根目录执行：

```bash
python ../nml-site-kit/scripts/sync-site-kit.py
```

同步是复制而非 symlink/junction；脚本会在 `site-kit/SOURCE_SHA` 中记录工具包完整提交号，便于追踪版本。`site-kit/` 已写入 `.gitignore`，无需提交。

`nml-site-kit` 默认是公开仓；若为私有仓，需设置仓库 secret `SITE_KIT_TOKEN` 供 CI 检出。

## 本地构建与测试

```bash
pip install -r requirements.txt
python -m unittest discover -s scripts -p "*_test.py" -v
python scripts/build.py
```

构建成功后产物位于 `dist/`，包含 `index.html`、`en/index.html`、`CNAME` 以及从 `site-kit/assets` 复制的静态资源。`dist/` 已写入 `.gitignore`。

## 发布

GitHub Actions 在 PR 上执行同步、依赖安装、单测与构建检查；在 `main` 推送时额外执行 `configure-pages → upload-pages-artifact(path: dist) → deploy-pages`。发布产物直接来自 `dist/`，不经过 Jekyll。

## 发布前检查

`site-kit.lock` 必须指向已验证的工具包提交。本地跨仓联调时允许 `python ../nml-site-kit/scripts/sync-site-kit.py --local`。在同步后进入 `site-kit` 执行 `npm ci` 和 `npx playwright install chromium`，再回到本站根目录运行以下命令。

```sh
python site-kit/scripts/check-output.py dist content https://nml-lang.org
node site-kit/tests/rendered.spec.mjs dist
```

热传导示例节选自 v0.5 语言规范 §3.2，未作为完整 CLI 程序验证。页面使用同一个 id 配对中英文译文。

## 许可证

版权所有 (c) 2026 NewtonRank (理秩科技)。本仓库的代码、脚本与模板采用 [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)，见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。引自 NML 规范与书稿的文档正文仍适用 CC BY 4.0；第三方资源（如 KaTeX，MIT）保留各自原许可。
