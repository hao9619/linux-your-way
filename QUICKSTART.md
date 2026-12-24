[返回首页](README.md) · [可勾选的验收表](docs/checklist.md)

# 换机速查 · 从空 U 盘到能写论文

适合已有 Windows 11、希望保留原系统的单盘 UEFI/GPT 笔记本。已经在用 Kubuntu 就从第 4 步开始。第一次分区请先看[安装详解](docs/install.md)。

### 1　先留退路

把资料备份到另一台设备，试着恢复一个项目。确认 Windows 恢复环境和恢复密钥可用。拍下磁盘管理完整布局。遇到加密、RAID、多个目标盘或不明分区，先核实，别按下文示例改盘。

### 2　试用

从 [Kubuntu 官网](https://kubuntu.org/download/) 取受支持的 LTS，校验 SHA256 后用 Rufus 写入空 U 盘。选错设备会清空数据。以 UEFI 模式启动，先选试用，测网络、触控、声音和一次短睡眠。重要硬件不可用就先停在这里。

### 3　留出空间再安装

在 Windows 磁盘管理里压缩健康的 NTFS 数据卷，留下未分配空间，不建新盘符。重启确认原文件正常。再进 U 盘安装器，按型号、分区顺序和容量核对目标。

| 看到什么 | 做什么 |
| --- | --- |
| 预留的未分配空间 | 在此新建 ext4，挂到 `/`，只格式化新分区 |
| 原有 EFI 系统分区 | 保留内容，挂到 `/boot/efi`，不格式化 |
| 其余 Windows 和恢复分区 | 保持原样 |
| EFI 警告或摘要出现删除、格式化旧分区 | 停下返回，先查[安装详解](docs/install.md) |

装好后先分别进 Kubuntu、Windows、Kubuntu，检查原文件，再用 Discover 更新、重启。保存启动 U 盘。

### 4　先能日用

在本仓库解压目录执行 `python3 tools/check.py`。按[硬件页](docs/hardware.md)检查麦克风和电源，手动睡眠正常后拔电运行 `python3 tools/check.py measure`，合盖两分钟再唤醒。先试默认录音，有声就跳过 Mic2 修复。

### 5　补齐工作环境

以下为可分开执行的三组软件。只写 Python 小脚本可以先用 `python3`。已有输入法可跳过第二行。写中文论文才需要第三行。

```bash
sudo apt-get --no-remove install git openssh-client tar python3-venv
sudo apt-get --no-remove install fcitx5 fcitx5-config-qt fcitx5-chinese-addons fcitx5-frontend-gtk3 fonts-noto-cjk
sudo apt-get --no-remove --no-install-recommends install texlive-xetex texlive-lang-chinese texlive-fonts-recommended latexmk biber texlive-bibtex-extra
```

在 KDE 虚拟键盘选 Fcitx 5，添加拼音，注销重登。按[工作环境页](docs/work.md)安装编辑器，复制 [paper](examples/paper) 到写作目录，进入副本运行 `latexmk -xelatex main.tex`，检查 `main.pdf` 的中文、公式和引用。

### 6　最后调手感

按[手势页](docs/gestures.md)匹配 KWin 插件，再按[桌面页](docs/desktop.md)调整面板。每换一个设置都记下原值。关机、重启、合盖唤醒后各用一次。新机参数不必和样机相同。填一份[私人机器档案](docs/checklist.md)，发生故障时只分享[脱敏的问题片段](docs/help.md)。
