# nmllang.github.io

[简体中文](README.zh-CN.md) | English

Repository for the `nml-lang.org` portal. The build script renders the Chinese and English Markdown under `content/` into a static homepage and publishes it to GitHub Pages; styles and scripts come from `nml-site-kit`, and Jekyll is not used.

## Directory layout

- `content/`: homepage sources; `index.md` is the Chinese homepage, `en/index.md` is the English homepage, and `CNAME` provides the custom domain.
- `templates/base.html`: shared page skeleton.
- `scripts/build.py`: build entry point, outputting `dist/`.
- `scripts/build_test.py`: build unit tests.
- `site-kit/`: copied from the sibling `nml-site-kit/`; a generated directory that is not committed.

## Syncing site-kit

`nml-site-kit/` is a standalone sibling repository. On the first build or after a toolkit update, run from this repository's root:

```bash
python ../nml-site-kit/scripts/sync-site-kit.py
```

Syncing copies files rather than creating a symlink/junction; the script records the toolkit's full commit SHA in `site-kit/SOURCE_SHA` for version tracking. `site-kit/` is listed in `.gitignore` and should not be committed.

`nml-site-kit` is public by default; if it is made private, set the repository secret `SITE_KIT_TOKEN` so CI can check it out.

## Local build and tests

```bash
pip install -r requirements.txt
python -m unittest discover -s scripts -p "*_test.py" -v
python scripts/build.py
```

On success, the output is in `dist/`, containing `index.html`, `en/index.html`, `CNAME`, and static assets copied from `site-kit/assets`. `dist/` is listed in `.gitignore`.

## Publishing

GitHub Actions runs syncing, dependency installation, unit tests, and a build check on pull requests; on pushes to `main` it additionally runs `configure-pages → upload-pages-artifact(path: dist) → deploy-pages`. The published site comes directly from `dist/`, without Jekyll.

## Pre-release checks

`site-kit.lock` must point to a verified toolkit commit. For local cross-repo integration, `python ../nml-site-kit/scripts/sync-site-kit.py --local` is allowed. After syncing, enter `site-kit` to run `npm ci` and `npx playwright install chromium`, then return to this site's root and run:

```sh
python site-kit/scripts/check-output.py dist content https://nml-lang.org
node site-kit/tests/rendered.spec.mjs dist
```

The heat-conduction example is excerpted from §3.2 of the v0.5 language specification and has not been verified as a complete CLI program. The Chinese and English pages use matching IDs to pair translations.

## License

Copyright (c) 2026 NewtonRank (理秩科技). Code, scripts, and templates in this repository are licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0); see [LICENSE](LICENSE) and [NOTICE](NOTICE). Documentation text originating from the NML specification and book remains under CC BY 4.0, and third-party assets (such as KaTeX, MIT) retain their respective licenses.
