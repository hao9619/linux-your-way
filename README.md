# Linux Your Way｜从装机到日用的系统定制指南

保留 Windows 11，把 Kubuntu 调成自己喜欢的样子。从 U 盘试用和双系统安装开始，逐步调整 KDE 桌面、触控板手势和合盖策略，再搭好中文输入、开发与论文写作环境。

换电脑时可以沿用这套流程。遇到涉及分区、驱动、输入设备和音频的步骤，先核对新机器的实际情况，再决定是否使用示例。

**[一页换机速查](QUICKSTART.md)　·　[第一次装双系统](docs/install.md)　·　[直接调桌面](docs/desktop.md)　·　[验收清单](docs/checklist.md)　·　[查故障](docs/help.md)**

## 第一次装，按这条路线走

在 GitHub 选择 **Code → Download ZIP**，解压后先读本页。建议把安装页和清单另存到手机或另一台电脑，制盘会清空目标 U 盘。文中的相对路径从本仓库根目录算起。

| 顺序 | 要做的事 | 做到什么再继续 |
| --- | --- | --- |
| 1 | [备份、试用、安装双系统](docs/install.md) | 能来回进入 Windows 和 Kubuntu，原文件还在 |
| 2 | [核对硬件、麦克风、电源和睡眠](docs/hardware.md) | 能录音，能合盖唤醒，拔电能切档 |
| 3 | [配置十项手势](docs/gestures.md) | 三指能导航，四指能选窗和回选 |
| 4 | [整理 KDE、拼音、QQ 和常用软件](docs/desktop.md) | 能输中文，能完成一次通话，面板可读 |
| 5 | [恢复 SSH、Python 和论文环境](docs/work.md) | 脚本能跑，中文 PDF 能生成，参考文献有编号 |
| 6 | [重启、更新、留一份机器档案](docs/checklist.md) | 下次故障时能说清上次正常的版本和最近改动 |

已经有能用的系统，可以直接选需要的章节。**不需要为了手势、美化或论文环境再分区。**

## 实装案例：机械革命星耀 14

这台电脑用一块 1 TB SSD，保留了 Windows 11 和 D 盘应用，盘尾约 228 GiB 分给 Kubuntu。开机默认进 Linux，偶尔从 GRUB 选 Windows。日常用浅色 KDE、顶部状态栏和底部悬浮应用栏。三指后退、前进，四指横滑连续选窗口，抬手确认。

![浅色 KDE 桌面布局示意，上方为托盘和时钟，下方是悬浮应用栏](assets/layout.svg)

最值得带到下一台电脑上的经验有三条。

- D 盘装满软件也可以先查可压缩空间。用 Windows 缩卷，保留原盘符，省下搬回全部软件的折腾。
- 录音没声音时，先分别测试每个输入。这台机器默认选到了无声的 Mic1，换到 Mic2 才听见人声。
- 判断合盖好不好用，除了看掉电，还要试开盖后的 Wi-Fi、输入和声音。两次约 53 分钟的记录，整段平均功耗分别为 **0.524 W、0.492 W**。[数据与局限](docs/hardware.md)

### 实测环境与换机注意事项

| 层次 | 本文依据 | 换机时怎么办 |
| --- | --- | --- |
| 实机样本 | 星耀 14，Ryzen AI 9 H 365、32 GB、核显、P916F-STX、BIOS 1.08 | 同名电脑也可能换屏、网卡或触控板 |
| 系统记录 | Kubuntu 26.04.1 LTS、内核 7.0.0-48-generic、Plasma / KWin 6.6.7、Wayland、Secure Boot 开启 | 选受支持的镜像，更新后重查版本，无需降级 |
| 按条件复用 | InputActions 0.9.x、BLTP7853 触控板、Mic2 音频源 | 核对驱动和版本，再决定是否启用对应配置 |
| 尚无完整结论 | 指纹全场景、NPU、所有外接端口、整夜功耗、跨系统续航对照 | 标为待测，别按机器型号推断 |

## 随附工具

- [Windows 预检](tools/windows-check.cmd) 生成一份本地硬件与分区报告。**报告留给自己，不要随仓库上传。**
- [离线计算器](tools/calculator.html) 下载后用浏览器打开，可估算分区空间与平均功耗。页面不读磁盘。
- [Linux 检查脚本](tools/check.py) 只读，使用系统 Python 3。`python3 tools/check.py` 查看基线，`python3 tools/check.py measure` 手动做一次合盖测量。
- [测量自检](tools/test_check.py) 运行 `python3 -B tools/test_check.py`，用模拟读数核对计算，不触发睡眠。
- [手势配置](examples/inputactions.yaml) · [麦克风配置](examples/85-xingyao-mic.conf.example) · [银灰齿轮](assets/Gear-Silver.svg) · [中文论文样例](examples/paper/main.tex)

仓库不含系统镜像、驱动、预编译 KWin 插件或个人配置备份。安装器写盘由你确认，工具不会自动分区、修改引导或授权输入设备。遇到异常可按[排障模板](docs/help.md)整理信息，公开前先去掉隐私内容。
