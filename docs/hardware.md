[首页](../README.md) / 02　硬件与合盖　→　[下一步：手势](gestures.md)

# 先留一份没有定制过的记录

在解压目录用普通用户打开终端。`check.py` 只用 Python 标准库，无需 pip。它查询型号、睡眠模式、可见设备和命令，不改变设置，也不录音录像。系统不提供某个命令时跳过对应检查。

```bash
python3 tools/check.py
plasmashell --version
kwin_wayland --version
powerprofilesctl list
powerprofilesctl get
```

把输出摘要和日期写到自己的[换机清单](checklist.md)里。先试内屏、亮度、键盘、触控板、Wi-Fi、蓝牙和扬声器。下一步只处理确实有问题的设备。

## 默认麦克风无声

先确认没有硬件静音、KDE 输入没有静音且音量合适；拔掉耳机并断开蓝牙耳麦。先在系统设置的声音页试切换输入。普通录音正常即可跳过整个修复。

若缺工具，`pactl` 来自 `pulseaudio-utils`，`pw-record` 和 `pw-play` 来自 `pipewire-bin`。以下步骤适用于 PipeWire 配合 pipewire-pulse 的桌面。

```bash
pactl get-default-source
pactl list short sources
rec=$(mktemp -d) && pw-record "$rec/default.wav"
```

说五秒话，按 Ctrl+C。留在同一终端，执行 `pw-play "$rec/default.wav"`。记下原默认源和实验目录，录音用完自行清理。不要选带 `.monitor` 的扬声器回放源。

**星耀 14 的特例**　Mic1 无声，Mic2 可用。只有列表第二列存在下列完整名称时，才用这段测试。其他电脑可用自己的真实源名单独测试，不要直接安装本机样例。

```bash
m=alsa_input.pci-0000_c1_00.6.HiFi__Mic2__source
pactl list short sources | cut -f2 | grep -Fx "$m" &&
  pw-record --target="$m" "$rec/mic2.wav"
```

按 Ctrl+C 后执行 `pw-play "$rec/mic2.wav"`。能听见就先在声音设置里把它选为默认，重登验证。**只有默认总跳回无声输入、指定 Mic2 始终有声、列表里没有 xy-mic**，才考虑下面的虚拟输入。

1. 打开 [配置样例](../examples/85-xingyao-mic.conf.example) 核对 `master`。确认设备完全一致，关闭会议、通话和播放软件，重启音频服务会短暂断声。
2. 从仓库根目录执行下面一段。若目标已存在，先看原件，勿覆盖。

```bash
d="${XDG_CONFIG_HOME:-$HOME/.config}/pipewire/pipewire-pulse.conf.d"
f="$d/85-xingyao-mic.conf"
if [ -e "$f" ] || [ -L "$f" ]; then
  echo "保留现有文件，请手工核对"
else
  mkdir -p "$d" && cp -n examples/85-xingyao-mic.conf.example "$f" &&
    systemctl --user restart pipewire-pulse && pactl list short sources
fi
```

3. 确认恰好有一个 `xy-mic`，运行 `pactl set-default-source xy-mic`，重新录一段**不指定设备**的音频。重启、合盖唤醒后各录一次。本机两次回放都有声，数字 Mic1 本身仍无声。
4. 撤回时先在 KDE 选回原输入。仅将这次新建的文件移出配置目录，再执行 `systemctl --user restart pipewire-pulse`，最后用 `pactl get-default-source` 复查。[PipeWire 模块说明](https://docs.pipewire.org/page_pulse_module_remap_source.html)

## 用同一台电脑切换两个摄像头

安装相机应用 `sudo apt-get --no-remove --no-install-recommends install guvcview`。接好设备后重新打开，在 Video Controls 的 Device 列表切换。若显示不全，先只查设备能力。

```bash
for v in /dev/video*; do
  test -c "$v" || continue
  echo "$v"
  udevadm info -q property -n "$v" | grep -E '^ID_V4L_(PRODUCT|CAPABILITIES)='
done
```

本机当时 FHD Camera、USB3 Video 各有一个 `:capture:` 视频入口，另有不带该标记的节点。**编号可能随插拔改变**。确认现场编号，关闭占用相机的应用。允许打开预览时才运行类似 `guvcview -d /dev/video2` 的命令。本机仅确认两个入口可访问，双路画面与录制仍待测。

## 接电性能，拔电节能

在 KDE 系统设置搜索“电源管理”，记下旧值，按接电、电池、低电量三种情形分别设置。样机接电选性能、电池选节能。没有性能档就保留系统提供的平衡档。保留低电量告警和临界电量保护。不要同时启用多套控制相同档位的服务。

插电、拔电、重新接电后分别运行 `powerprofilesctl get`。本机前两次是 `performance`、`power-saver`，回插后的自动切换还没记下。若没有切换，先看 KDE 对应场景和电源服务，再决定是否改动。

## 合盖两分钟后，怎么知道机器真的睡了

1. 看 `cat /sys/power/mem_sleep`，方括号里是当前模式。本机只有 `[s2idle]`。先留着，不强制改固件睡眠模式。
2. 保存文件，先从菜单手动睡眠、唤醒。确认能锁屏、解锁、联网。再把合盖动作设置为睡眠，单独核对外接显示器时的行为。
3. 电量充足、拔掉电源、机器放桌上，运行 `python3 tools/check.py measure`。看到起点再合盖，约两分钟后开盖解锁，回到同一个终端按回车。脚本不会主动挂起。
4. 如果明显升温、黑屏、唤醒反复或系统挂起失败，停止长测，避免放入背包。参考[排障页](help.md)。正常再试 30～60 分钟，唤醒后重试 Wi-Fi、手势、录音和锁屏。

### 两次实测

| 日常应用 | 计时 | 电池起止 Wh | 计时内硬件睡眠 | 整段平均功耗 |
| --- | ---: | ---: | ---: | ---: |
| 关闭 | 3229.14 秒 | 72.937 → 72.467 | 99.4% | 0.524 W |
| 打开 | 3177.00 秒 | 71.576 → 71.142 | 99.6% | 0.492 W |

计算方法为消耗的 Wh 除以小时数。两组总耗电 0.904 Wh，按总时长算约 0.508 W，包含合盖前和开盖后操作。每种场景只测一次，不能凭这点差异判断软件对耗电的影响。没有整夜或 Windows 同负载对照。

工具仅在一次挂起成功、失败计数不变且硬件计时有效时显示占比。电池只报百分数就只比较百分点。短测电量不变常受读数精度影响。多电池或内核不提供计数时，可用[离线计算器](../tools/calculator.html)记能量差，睡眠结论单独核对。
