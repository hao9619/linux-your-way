[首页](../README.md) / 04　桌面与输入　→　[下一步：开发和论文](work.md)

# 先把中文打顺，再整理桌面

## 1　KDE Wayland 上的拼音

如果现有中文输入正常就保留。缺包时通过 Discover 或终端安装。

```bash
sudo apt-get --no-remove install fcitx5 fcitx5-chinese-addons fcitx5-config-qt fcitx5-frontend-gtk3 fonts-noto-cjk
```

在系统设置搜索“虚拟键盘”，选 Fcitx 5，打开 Fcitx 5 配置添加“拼音”。如果列表空，取消只显示当前语言。保存工作、注销重登。在 Kate、浏览器、终端各试一句中文。需要连续联想时打开拼音预测，词库按需导入，样机没有启用云拼音。避免同时启动两套输入法框架。

### 只有 QQ 打不出中文

先在其他窗口确认拼音能用。完全退出 QQ，包括托盘进程。仅当 QQ 实际路径为 `/opt/QQ/qq` 时，用下列命令试一次。

```bash
env GTK_IM_MODULE=fcitx XMODIFIERS=@im=fcitx /opt/QQ/qq --ozone-platform=x11 --gtk-version=3
```

本机该组合恢复了输入。若仍无效，别保存。可能有高分屏缩放差异，升级后可先试原生方式。

若有效，按 Alt+F2 运行 `kmenuedit`，选 QQ，先保存原设置截图。

- 环境变量加入 `GTK_IM_MODULE=fcitx XMODIFIERS=@im=fcitx`，保留无关变量。
- 程序路径保持原样。命令行参数前加 `--ozone-platform=x11 --gtk-version=3`，保留原来的 `%U` 等占位符，已有同名参数就替换。
- 保存，从托盘退出 QQ，再分别从菜单、固定图标启动验证。撤回时只还原 QQ 的启动项，避免全桌面更改输入变量。

## 2　按需安装常用应用

| 软件 | 下载入口 | 安装后做一次 |
| --- | --- | --- |
| Edge | [微软](https://www.microsoft.com/edge/download) | 登录同步、网页会议、共享窗口 |
| QQ、微信 | [QQ](https://im.qq.com/linuxqq/index.shtml)、[微信](https://linux.weixin.qq.com/) | 中文、截图、文件收发、通知和通话。先保留原 Windows 聊天资料 |
| 网络代理（可选） | [Clash Verge Rev 发布页](https://github.com/clash-verge-rev/clash-verge-rev/releases) | 用自己的配置先试系统代理，复查 Git、SSH、局域网直连、退出恢复和睡眠重连 |
| VS Code | [Linux 安装说明](https://code.visualstudio.com/docs/setup/linux) | 打开本地工程，再配置远程连接 |

确认 `dpkg --print-architecture` 的结果，按架构从官方获取包。在下载目录用 Discover 打开，或用 `sudo apt-get --no-remove install ./实际文件名.deb`。一次装一个，确认来源与变更列表。订阅地址、认证信息和通信内容不要放进公开仓库。

## 3　做一个浅色双面板桌面

![顶栏放托盘与时间，底部悬浮面板仅放应用的示意图](../assets/layout.svg)

先用系统自带浅色主题和蓝紫色壁纸，确认锁屏、通知、菜单和标题栏清晰。样机为 2880×1800、120 Hz、160% 缩放，新机器从原生分辨率和系统推荐缩放起步。更高刷新率的功耗需要单独比较。

1. 在桌面右键进入编辑模式。先拍下原布局。保留当前面板，在顶部加一个空面板，设全宽。
2. 顶部依次放弹性间隔、系统托盘和数字时钟。把日期与时间排成一行。若状态图标跑到左边，先退出编辑模式再看间隔位置。网络、蓝牙或音量出现两份时，核对独立小部件和系统托盘。
3. 确认新托盘和时钟能工作，才移走底部的重复组件。底部用“仅图标任务管理器”，居中、适合内容、悬浮，固定常用程序。保留一个能打开启动器的入口。
4. 在桌面特效里试“虚化”，先在浅色窗口最大化时看文字可读性。动效按手感选，合盖恢复后观察窗口是否闪烁。
5. 想细调再从 [Panel Colorizer 上游](https://github.com/luisbocanegra/plasma-panel-colorizer) 核对兼容版本。用“添加小部件 → 获取新小部件”安装，为两个面板分别添加实例、单独保存预设。本机用 8.3.0，参数如下。

| 部位 | 本机保留值 | 验收 |
| --- | --- | --- |
| 顶栏 | 自定义背景不透明度 0.45，单行时钟 | 深浅壁纸、最大化窗口都要看清托盘 |
| 底栏 | 四角半径 24，主边框白色、宽 1、不透明度 0.35 | 两端圆角、图标点击和右键菜单位置 |
| 系统图标 | Papirus-Light，系统设置单独换成银灰齿轮 | 固定图标和菜单都能打开系统设置 |

底栏圆角外曾有方形残影。只在发现这个问题时试关底栏的原生背景，保留自定义背景。本机方角消失、点击正常。原生模糊可能随之消失，菜单位置也要复查。效果不好就重新启用原生背景，移走对应的 Colorizer 实例。

### 图标、终端与登录界面

- 通过外观设置选 [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme) 的浅色变体。把[银灰齿轮](../assets/Gear-Silver.svg)复制到不会随下载目录清空的位置，如 `~/.local/share/custom-icons/`。用 `kmenuedit` 选“系统设置”，点图标，选这个 SVG。撤回只需换回原图标。
- 正文字体可从 Noto Sans 10 pt 开始。Konsole 看不清时新建配置方案，在外观里选已安装的等宽字体，先试 12 pt，设为默认。VS Code 的 `terminal.integrated.fontSize` 可独立试 16。
- 锁屏背景和 SDDM 登录页分开设置。优先只换背景，保留密码和唤醒锁屏策略。先用 Meta+L 验证锁屏。保留原 GRUB 引导菜单。
- 精简时先检查自启动、索引目录和重复应用。大项目和虚拟环境可排除索引。不要批量禁用网络、音频、输入法、桌面门户或电源服务。
