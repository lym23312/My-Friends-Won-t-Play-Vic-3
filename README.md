# My Friends Won't Play Vic 3 — AI Great Powers CN

本仓库用于为 [My Friends Won't Play Vic 3 — AI Great Powers](https://github.com/Aguiar012/My-Friends-Won-t-Play-Vic-3) 提供简体中文翻译。

## 使用本地桥接

[下载完整仓库](https://github.com/lym23312/My-Friends-Won-t-Play-Vic-3-CN/archive/refs/heads/main.zip) 并解压。游戏端和桥接页请使用同一版本，以便正确处理中文输入、回复和已读状态。

1. 把仓库的 [mod](mod) 文件夹复制到《维多利亚 3》用户目录的 `mod` 下，将复制后的文件夹命名为 `gabinete_ia`。确认目录中有 `gabinete_ia/.metadata/metadata.json`。在启动器中启用这份模组，避免与工坊原版同时加载。
2. 在装有 Python 3 的 Windows 上，双击仓库根目录的 `点我启动桥接页.cmd`。脚本会在本机提供 [web](web) 中的网页。保持命令窗口和浏览器标签页开启，也可在原浏览器中打开 [本地桥接页](http://127.0.0.1:52934/)。
3. 在网页中选择游戏用户目录，通常为 `文档/Paradox Interactive/Victoria 3`。已有本地桥接配置时，使用原来的浏览器配置文件和地址即可继续使用。

## 可选模组

按需将以下文件夹复制到游戏用户目录的 `mod` 下，保留文件夹名，并在启动器中单独启用。

- [本地桥接提示](optional/ai_great_powers_zh) 将连接说明指向本地桥接页，加载在主模组之后。主模组已包含中文输入功能。
- [Victorian Century 兼容补丁](optional/ai_great_powers_vc_compat) 让桥接页识别该模组的历史日志和专属法律。使用 Victorian Century 时，加载顺序为 Victorian Century、My Friends Won't Play Vic 3、此兼容补丁。
