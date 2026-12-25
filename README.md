# 朗页 ReadPage

**打开就能写，写完就能发。** 朗页是一款装在 Windows 上的桌面网页编辑器（Electron），在单个窗口里完成写内容、排版式、插素材、做检查，最后导出一份干净的独立 HTML 文件。

- **产品官网（WorkBuddy 部署）**：[https://readpage-official.app.workbuddy.host/?sharecode=WXFPH6AXMZ](https://readpage-official.app.workbuddy.host/?sharecode=WXFPH6AXMZ)
- **官网直链下载（EXE）**：[ReadPage-Setup-1.0.0.exe](https://readpage-official.app.workbuddy.host/downloads/ReadPage-Setup-1.0.0.exe?sharecode=WXFPH6AXMZ)
- **GitHub Release 下载（EXE）**：[ReadPage-Setup-1.0.0.exe](https://github.com/room0815/readpage/releases/download/v1.0.0/ReadPage-Setup-1.0.0.exe)（也可在 [Releases 页面](https://github.com/room0815/readpage/releases/tag/v1.0.0) 查看）
- **开源许可**：[MIT License](./LICENSE) · 版权所有 © 2026 竹意飞梦

## 下载与安装（Windows 10 及以上，64 位）

任选以下渠道下载 `ReadPage-Setup-1.0.0.exe`：

1. **官网直链（推荐国内访问）**：[直接下载](https://readpage-official.app.workbuddy.host/downloads/ReadPage-Setup-1.0.0.exe?sharecode=WXFPH6AXMZ)，或打开[产品官网](https://readpage-official.app.workbuddy.host/?sharecode=WXFPH6AXMZ)点击「下载 Windows 安装包」（注意直链需带上 `sharecode` 参数）。
2. **GitHub Release**：[直接下载](https://github.com/room0815/readpage/releases/download/v1.0.0/ReadPage-Setup-1.0.0.exe)，页面地址 [v1.0.0 Release](https://github.com/room0815/readpage/releases/tag/v1.0.0)。

两个渠道为同一安装包：大小 112,043,111 字节（106.85 MiB），SHA256 为 `D3CA0F37018D0A6BD98D3E94B969F8D16401EB192ED4845F13DDD7E58954D777`。

1. 双击运行安装向导，也可在安装目录页自定义位置。
2. 默认安装到 `%LOCALAPPDATA%\Programs\ReadPage`（仅当前用户安装，**不需要管理员权限**）。
3. 安装完成后可勾选「立即打开朗页」，也可以从桌面或开始菜单启动「朗页」。
4. 卸载：使用开始菜单「朗页 → 卸载 朗页」或系统「设置 → 应用 → 安装的应用」中的卸载入口。

> **关于 SmartScreen 提示**：本安装包为开发者自行构建、未购买代码签名证书，Windows SmartScreen 可能显示「Windows 已保护你的电脑 / 未知发布者」。可点击「更多信息 → 仍要运行」。也可以在下载页核对文件大小与 SHA256 哈希后再运行。

## 功能概览

- **三种视图同步**：设计视图、拆分视图、代码视图编辑同一份文档，代码改动可写回设计区。
- **经典桌面布局**：菜单栏、工具栏、文件夹列表、16 个任务窗格、快速标记选择器与状态栏。
- **素材与排版**：插入图片、视频（含字幕与文字说明）、超链接、链接卡片和表格；支持字体、颜色、列表、缩进与样式管理。
- **编码与本地文件**：新建、打开、保存、另存为；自动判别 UTF-8 与 GBK 文件并保留换行；查找、替换、转到行、撤销与重做。
- **无障碍检查与导出**：九类页面检查（替代文字、标题层级、链接文本、对比度、表单标签、主内容地标、视频说明等），支持问题定位与修复、朗读本页；导出单文件 HTML，样式内联、不额外注入脚本。
- **键盘与读屏友好**：菜单、窗格、对话框和检查项均可键盘到达（Alt / F10 进入菜单、F1 打开快捷键速查表），支持高对比、大字号和系统「减少动效」设置。
- **本机离线运行**：无需注册登录，不上传文档；设置保存在本机 `localStorage`。外部 http(s) 链接会交给系统默认浏览器打开，不会替换编辑器窗口。

## 源码结构

```text
main.js                 Electron 主进程：窗口、单实例锁、外链保护
page.html               编辑器全部界面与逻辑（自包含 HTML/CSS/JS）
package.json            包信息与开发依赖（Electron 45.3.1）
electron-builder.yml    生成 win-unpacked 运行目录的配置
installer/readpage.nsi  单文件 NSIS 安装/卸载脚本（LZMA 固实压缩）
scripts/build.py        一键构建脚本：打包 app.asar 并调用 makensis
buildRes/icon.ico       应用与安装程序图标
```

## 从源码构建

环境要求：Node.js（建议 22 LTS）与 npm、Python 3、NSIS 3（`makensis`）。

```bash
npm install

# 开发预览（注意：若终端设置了 ELECTRON_RUN_AS_NODE=1，请先清除该环境变量）
npm start

# 构建 win-unpacked 并生成单文件 NSIS 安装程序
# 输出：build/release/ReadPage-Setup-1.0.0.exe
python scripts/build.py
```

若 `makensis` 不在 `PATH` 中，可设置环境变量 `MAKENSIS` 指向 `makensis.exe`（脚本也会自动查找 `%LOCALAPPDATA%\electron-builder\Cache\nsis` 下的缓存）。

仅生成解压目录而不打安装包：

```bash
npm run pack:dir
```

## 安全说明

- 渲染进程开启 `contextIsolation: true`、`nodeIntegration: false`。
- 安装程序仅写入当前用户目录与 `HKCU` 注册表，并注册到当前用户卸载列表。

## 许可证

本项目以 [MIT License](./LICENSE) 开源。

Copyright (c) 2026 竹意飞梦
