# JLU-TADF-AI 软件使用说明书

本仓库保存 JLU-TADF-AI 的 Sphinx 使用说明书源文件及静态网站。网站由 GitHub Actions 自动构建，并发布到 GitHub Pages。

## 在线文档

GitHub Pages 首次部署完成后，可通过以下地址访问：

https://chengyu23.github.io/JLU-TADF-Manual/

## 本地构建

```powershell
python -m pip install -r requirements.txt
python -m sphinx -E -a -b html source build/html
```

构建入口：`build/html/index.html`。

推送到 `main` 分支后，GitHub Actions 会重新构建并部署网站。首次启用时，请在仓库 **Settings → Pages → Build and deployment** 中将发布来源设为 **GitHub Actions**。
