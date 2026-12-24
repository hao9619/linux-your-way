[首页](../README.md) / 01　装双系统　→　[下一步：硬件](hardware.md)

# 从 Windows 11 到第一次双系统启动

适用于一块内置 SSD、UEFI 启动、GPT 分区表、已有 Windows 的电脑。只想试试 Linux，做到第 2 步就够了。新空盘只装 Kubuntu 时，仍先备份和试用，可跳过 Windows 缩卷。多硬盘、RAID、动态磁盘、单位托管设备或不清楚加密状态时，先确认实际存储方案。

## 1　不碰分区，先确认自己能恢复

- 用外置盘或另一台电脑备份文件，随机取一份文档和一个项目还原试开。保存浏览器、聊天和本地未提交的资料。确认备份后断开备份盘。
- 打开 `msinfo32` 看 BIOS 模式是否为 UEFI。打开 `diskmgmt.msc`，右击目标磁盘左侧的“磁盘 0”等区域，在属性的“卷”页确认 GPT。拍下所有分区的顺序、类型和大小，自己保存。
- 用 Windows 管理员终端检查 `manage-bde -status` 和 `reagentc /info`。确认[恢复密钥能从另一台设备取到](https://support.microsoft.com/zh-cn/windows/security/encryption/find-your-bitlocker-recovery-key)，准备好 [Windows 恢复途径](https://support.microsoft.com/zh-cn/windows/experience/backup-recovery/recovery-options-in-windows)。磁盘有 BitLocker 或设备加密时，本页的普通未加密卷步骤先停下。按设备管理要求处理并复查，暂停保护和完成解密是两件事。
- 安装前决定 Linux 是否也需要加密。下面示例为普通 ext4。需要加密时请先确定安装器支持的方案与恢复方式，避免之后再搬一次资料。

可选省事办法：先看一遍 [windows-check.cmd](../tools/windows-check.cmd)，复制到本机可写的私人目录，再双击。它调用 PowerShell 查询信息，生成同目录的 `Windows-Preflight-日期-时间.txt`。`Unavailable` 代表查不到，不能当成已关闭加密。脚本不收集恢复密钥。

## 2　做 U 盘，先试用

1. 从 [Kubuntu 官网](https://kubuntu.org/download/) 下载适合机器的受支持 LTS 镜像。本文样机使用 amd64。用 PowerShell 算下载文件的哈希，与[官方镜像目录](https://cdimage.ubuntu.com/kubuntu/releases/)中同一版本、同一文件名的 SHA256SUMS 比较。可按 [Ubuntu 校验说明](https://documentation.ubuntu.com/security/software-integrity/image-verification/)进一步验签。结果不同就停下。
2. 准备容量足够的空 U 盘（例如 16 GB），在 [Rufus](https://rufus.ie/zh/) 中按**型号和容量**确认设备，选择 ISO 开始写入。目标 U 盘会被清空，若提示强制 DD 模式可按镜像要求写入。
3. 接好电源。重启后用电脑的一次性启动菜单选择 UEFI U 盘，选试用或进入 Live 桌面，暂不安装。保留现有安全启动设置。看不到硬盘时先停下排查控制器，别直接把 RST/RAID 切到 AHCI。
4. 试 Wi-Fi、触控板、亮度、扬声器、耳麦、摄像头。无未保存工作时手动睡眠一次，再合盖两分钟。反复黑屏、发热或掉设备就先回 Windows。退出试用时若明确提示移除安装介质，拔 U 盘后按回车。

在下载目录打开 PowerShell，按提示输入实际文件名。

```powershell
$iso = Read-Host "ISO 文件名（含 .iso）"
Get-FileHash -Algorithm SHA256 -LiteralPath $iso
```

## 3　在 Windows 腾出空间

已有足够的未分配空间就跳过。普通健康 NTFS 数据卷可按[微软缩卷说明](https://learn.microsoft.com/en-us/windows-server/storage/disk-management/shrink-a-basic-volume)操作。

1. 在磁盘管理里右击选定的卷，选“压缩卷”。先看上限和压缩后剩余容量，再取消。没有 D 盘时不要按示例找盘符。
2. 结合 Windows 要继续使用的空间估预算。可打开[本地计算器](../tools/calculator.html)。例如计划留给 Linux 200 GiB，Windows 对话框对应 204800 MB。可压缩上限小于这个数就重新规划。不要搬程序目录来硬凑容量。
3. 确认备份和目标卷后执行压缩。盘尾黑色区域保持**未分配**，不要建 E 盘。重启回 Windows 测原文件和常用软件，保存分区新截图。双系统共用数据盘时关闭 Windows 快速启动，避免在 Linux 写入仍休眠的 Windows 卷。

样机从 D 盘压出 227 GiB，加上相邻原有空闲约 901 MiB，安装器看到约 227.88 GiB。两个数字对应不同步骤。

## 4　安装器里只改预定区域

重新从 U 盘以 UEFI 方式启动，打开安装器，选语言、键盘、时区。先核对磁盘型号与容量，再选手动分区。**保留 Windows 时不要选清空整盘。** 在 Live 终端可用以下命令交叉核对。

```bash
test -d /sys/firmware/efi && echo UEFI
lsblk -o NAME,SIZE,TYPE,FSTYPE,PARTTYPENAME,MOUNTPOINTS
```

| 安装器中的位置 | 挂载点 | 允许的操作 |
| --- | --- | --- |
| 内置盘上 Windows 已有的 EFI 系统分区（ESP，通常是 FAT32） | `/boot/efi` | 保留内容，**不勾选格式化**，安装器会写入引导文件 |
| 确认过的未分配空间 | `/` | 只在这里新建 ext4 根分区并格式化新分区 |
| Windows 系统、数据、微软保留、恢复和厂家分区 | 留空 | 全部保留，不调整边界 |
| U 盘 | 留空 | 只当安装介质 |

**写入前最后看一次摘要。** 如果有删除旧分区、格式化 ESP、设备号对不上、ESP 空间警告或无法确认目标盘，返回上一步，先拍下布局并退出。示例盘的 100 MiB ESP 遇到安装器 300 MiB 的警告，最终能启动且余约 57 MiB。这个特例不能证明新机器可以忽略警告。先查清当前版本要求和备份方案，别盲目移动分区或新建第二个 ESP。

## 5　完整走一遍启动闭环

安装完成按提示移除 U 盘，第一次进入 Kubuntu 后核对系统盘、EFI 和联网。保留安装 U 盘和旧内核。

```bash
findmnt /
findmnt /boot/efi
df -h / /boot/efi
uname -r
systemctl --failed --no-pager
systemctl --user --failed --no-pager
```

重启，从 GRUB 进入 Windows，打开 D 盘文件和常用应用。关机再开机，确认还能进 Kubuntu。另用固件一次性菜单试 Windows Boot Manager。失败先看[恢复路线](help.md)，不继续装插件。

接电用 Discover 更新并重启。也可用终端先模拟，确认包列表符合预期再执行最后一行。保留已知可用的旧内核。

```bash
sudo apt-get update
apt-get -s --with-new-pkgs --no-remove upgrade
sudo apt-get --with-new-pkgs --no-remove upgrade
```

再核对一遍启动、网络、触控、声音和睡眠。现在去[建立硬件基线](hardware.md)。
