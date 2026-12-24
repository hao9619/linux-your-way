[首页](../README.md) / 03　手势　→　[下一步：桌面和中文](desktop.md)

# 把十项高频动作放回触控板

先用 KDE 原生手势。需要下表的改绑能力再装插件。准备可用键盘或鼠标，保存工作。以下组合在 Plasma / KWin 6.6.7、Wayland、BLTP7853 上使用过，旧插件不随仓库分发。

| 手势 | 轻点 | 上滑 | 下滑 | 左滑 | 右滑 |
| --- | --- | --- | --- | --- | --- |
| 三指 | 鼠标中键 | 最大化，已最大化则保持 | 最小化 | 后退 | 前进 |
| 四指 | 播放或暂停 | 概览 | 最小化全部 | 反向逐项选窗 | 正向逐项选窗 |

## 1　先让插件和当前桌面匹配

```bash
echo "$XDG_SESSION_TYPE"
kwin_wayland --version
dpkg-query -W kwin-wayland libkwin6 libqt6core6t64
apt-cache policy kwin-dev
```

按 [InputActions 的 KWin 安装页](https://wiki.inputactions.org/main/getting-started/installation/kwin.html)选与你的版本匹配的 **KWin 插件和控制工具**。先看是否有可信的匹配包。样机没有现成包，在同版本的隔离构建环境编译了 [KWin 插件 v0.9.2.1](https://github.com/InputActions/kwin/tree/v0.9.2.1) 与 [ctl v0.9.0.0](https://github.com/InputActions/ctl/tree/v0.9.0.0)。用其他版本时按上游对应版本核对语法。

没有匹配包时可先跳过本章。要自行编译，按上游 Dependencies 和 Installation 在**匹配目标架构、KWin 和 Qt 包版本**的构建环境操作，避免在日用轻薄本堆编译依赖。保留构建版本与卸载方式。不要混装面向其他 KWin 的二进制文件。升级 KWin 后插件异常先停用，再查匹配版本，更新插件后注销重登。

## 2　先做两个 KDE 设置

- 在系统设置的“触摸板”中开启轻触点击，映射为单指左键、双指右键、三指中键。原生手势负责第十项，避免插件重复发中键。
- 在“KWin 脚本”中启用“最小化全部”，在“桌面特效”里启用 InputActions。按需注销重登。核对 `inputactions devices list` 和 `inputactions config issues`，连接失败先查插件是否加载。

## 3　导入规则，保留旧文件

从仓库根目录执行。先读 [inputactions.yaml](../examples/inputactions.yaml)。下方命令只为**没有配置文件**的用户新建文件。遇到系统配置、空文件、个人配置或软链接都停下。

```bash
cfg="${XDG_CONFIG_HOME:-$HOME/.config}/inputactions/config.yaml"
if [ -e /etc/inputactions/config.yaml ] || [ -e "$cfg" ] || [ -L "$cfg" ]; then
  echo "已有配置，请先备份再手工合并"
else
  mkdir -p "$(dirname "$cfg")" && cp -n examples/inputactions.yaml "$cfg"
fi
```

已有个人文件时先在文件管理器里复制一份，放到私人备份目录。文件为空可把示例全文粘进去。已有规则只合并对应的 `device_rules` 和 `touchpad.gestures` 列表，替换冲突动作。顶层键不要重复，缩进使用空格。系统级配置由管理员管理时，先核对两套配置如何合并。

```bash
inputactions config reload
inputactions config issues
```

如果报告行号和列号，从该行及上一行开始比对缩进。本机初次粘贴时就因多缩进报过 `Illegal map value`。无报错后开四个窗口，在浏览器和文件管理器中分别测试。四指轻点还要有支持媒体控制的播放器。仅这一项失败时检查[上游设备说明](https://wiki.inputactions.org/main/getting-started/installation/kwin.html)，别给所有输入设备开放读取权限。样机无需额外授权即可使用。

## 4　为什么这样调

| 参数 | 最终记录 | 作用 |
| --- | --- | --- |
| `motion_threshold_3` | 6 | 判断三指及以上滑动方向所用的局部位移，三指也会受影响 |
| `angle` 与 `bidirectional` | `"325-35"` 与 `true` | 横向正反各容许偏离 35°，只改四指横滑 |
| `interval` | −40 / +40 | 每走满一步向反向或正向选一个窗口 |
| `end_cancel` | 释放左 Alt | 抬手或被取消时结束选窗，避免 Alt 一直按住 |

最早的模板步距为 ±45。调整角度前，实机已是 ±40。方向容差从默认 ±20° 放宽到 ±35° 后，停住能保持选窗，慢滑也更容易触发。偶尔继续滑一小段才出现列表，保留了 ±40。**不要同时改角度、阈值和步距**，否则很难判断哪项有效。

曾有两段滑动在四触点降到三触点约 100 ms 后被独立的 libinput 实例取消，距全抬手还有约 314 和 220 ms。这个结果解释了一种可能的提前确认方式，无法证明当时 KWin 收到完全相同的事件。角度调整后的成功率还没有完整的 20 次统计。

## 5　验收与撤回

先向右慢滑，列表出现后停一秒，再向左回选，抬手确认。然后试轻点、下滑两次、原生 Alt+Tab、打字误触，以及唤醒后是否保留。用相同起点、方向和距离比较正常与慢滑。记录“从未出现”“延后出现”“中途消失”“出现但选中项不动”，这四种表现的原因可能不同。

要撤回，先停用 InputActions，恢复原 YAML；若是新建文件，仅把它移出配置目录。恢复原来的轻触映射和“最小化全部”开关。重新启用插件后再重载、检查。若只想撤回角度改动，用同级 `direction: left_right` 替换 `angle` 与 `bidirectional` 两行，其他键保持原样。

源码对照：[按指数量取阈值](https://github.com/InputActions/core/blob/40331fa79fc9a5ac74281ee7c4d67f7e25ce5ed2/src/libinputactions/handlers/TouchpadTriggerHandler.cpp#L305-L314) · [方向匹配](https://github.com/InputActions/core/blob/40331fa79fc9a5ac74281ee7c4d67f7e25ce5ed2/src/libinputactions/triggers/SwipeTrigger.cpp#L48-L58) · [步距累计](https://github.com/InputActions/core/blob/40331fa79fc9a5ac74281ee7c4d67f7e25ce5ed2/src/libinputactions/actions/TriggerAction.cpp#L103-L141)。
