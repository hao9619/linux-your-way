"""Kubuntu 快照与合盖测量。只读，无需管理员权限，Python 3.9+。"""
import argparse
import os
import platform
from pathlib import Path
import shutil
import sys
import time


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    try:
        return Path(path).read_text(encoding="utf-8").strip()
    except (OSError, UnicodeError):
        return ""


def check():
    print("内核", platform.release(), "架构", platform.machine(),
          "会话", os.getenv("XDG_SESSION_TYPE", "未知"))
    print("主板型号", read("/sys/class/dmi/id/board_name") or "未知",
          "固件版本", read("/sys/class/dmi/id/bios_version") or "未知")
    print("UEFI 接口可见", Path("/sys/firmware/efi").exists(),
          "睡眠", read("/sys/power/mem_sleep") or "未知")
    if os.path.ismount("/boot/efi"):
        print(f"EFI 空闲 {shutil.disk_usage('/boot/efi').free / 1024**2:.1f} MiB")
    else:
        print("未发现 /boot/efi 挂载，余量未知")
    names = {read(p) for p in Path("/sys/class/input").glob("event*/device/name")}
    print("触控板", sorted(n for n in names if "touchpad" in n.lower()) or "请在系统设置中检查")
    for path in sorted(Path("/sys/class/video4linux").glob("video*/name")):
        print(path.parent.name, read(path), "（可能是元数据节点）")
    for group in ("git ssh tar python3 code codex claude", "fcitx5 inputactions powerprofilesctl",
                  "pw-record pactl guvcview", "xelatex latexmk bibtex biber"):
        print("PATH 中未找到", ", ".join(c for c in group.split() if not shutil.which(c)) or "无",
              f"（检查了 {group}）")
    print("命令存在不保证能用。先在本机核对，公开前检查设备名。")


def snapshot():
    cells = [p for p in Path("/sys/class/power_supply").glob("*")
             if read(p / "type") == "Battery" and read(p / "scope") != "Device"]
    require(len(cells) == 1, "需要恰好一块可识别的内置电池。")
    cell = cells[0]
    require(read(cell / "status") == "Discharging", "请断开充电器，在电池放电时测试。")
    def integer(p):
        value = read(p)
        return int(value) if value.isdigit() else None
    now, full = integer(cell / "energy_now"), integer(cell / "energy_full")
    if now is None or not full:
        now, full = integer(cell / "capacity"), 100
        require(now is not None, "无法读取电量。")
        unit = "%"
    else:
        unit = "µWh"
    stats = Path("/sys/power/suspend_stats")
    return dict(at=time.clock_gettime(time.CLOCK_BOOTTIME), cell=cell.name,
                now=now, full=full, unit=unit, success=integer(stats / "success"),
                fail=integer(stats / "fail"), hw=integer(stats / "last_hw_sleep"))


def compare(a, b):
    seconds = b["at"] - a["at"]
    require(a["full"] > 0 and seconds > 0 and a["cell"] == b["cell"] and a["unit"] == b["unit"]
            and a["now"] >= b["now"] >= 0, "数据不可比，请全程断电重测。")
    loss = a["now"] - b["now"]
    lines = [f"计时 {seconds/60:.1f} 分钟，掉电 {100*loss/a['full']:.2f} 个百分点"]
    if loss and a["unit"] == "µWh":
        lines.append(f"整段平均功耗 {loss*0.0036/seconds:.2f} W")
    if not loss:
        lines.append("未读出电量变化，注意计量精度。")
    if (a["success"] is not None and b["success"] == a["success"] + 1
            and a["fail"] is not None and a["fail"] == b["fail"]
            and b["hw"] is not None and 0 < b["hw"] <= seconds*1e6):
        lines.append(f"一次挂起，硬件睡眠占整个计时窗口 {b['hw']/seconds/1e4:.1f}%")
    else:
        lines.append("无法确认一次有效硬件睡眠，请核对计数和日志。")
    return lines


def measure():
    require(sys.platform == "linux", "测量需在 Linux 下进行。")
    a = snapshot()
    print("起点", a)
    input("现在可手动合盖，开盖后按回车。脚本不会让电脑自动睡眠。")
    b = snapshot()
    print("终点", b)
    print(*compare(a, b), sep="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="check", choices=["check", "measure"])
    args = parser.parse_args()
    require(sys.platform == "linux", "仅适用于 Linux")
    if args.action == "measure":
        measure()
    else:
        check()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, EOFError, KeyboardInterrupt) as exc:
        sys.exit(f"已停止 {exc}")
