# Thermal Control Center for Dell G15 5510

Fork of [AlexIII/tcc-g15](https://github.com/AlexIII/tcc-g15) based on
[ec63fa3](https://github.com/AlexIII/tcc-g15/tree/ec63fa3343c04396f2045809f6834afbbeaf26f4)
(1.6.5 source). Original work by AlexIII and contributors. This fork retains the [GPL v3 license](LICENSE).

## Dell G15 5510 适配说明

在一台配备 i5-10200H 和 RTX 3050 Laptop GPU 的 G15 5510 上，戴尔 AWCC 的 GPU 传感器 6 连续返回 0 °C，同时 NVIDIA 驱动读数为 58–60 °C。CPU 温度和两个风扇的转速均能正常读取。

- 主窗口、托盘和过热保护优先使用 NVIDIA 驱动自带的 NVML 读取第一块 NVIDIA 显卡的核心温度。读取失败时回退到戴尔 WMI。
- 两个来源均无有效读数时显示 `--`，保留原有的温度缺失保护逻辑。启用 Fail-safe 后，持续缺失读数也可能触发 G Mode。
- 修复深色界面下模式单选框和 Fail-safe 复选框不清晰的问题。CPU 温度、风扇控制和保护阈值逻辑保持不变。

请从本仓库源码运行或构建。上游发布的安装包不包含此适配。运行前请先退出其他温控程序实例。

## Changes in this fork

On the tested G15 5510, Dell GPU sensor 6 repeatedly reported 0 °C while NVIDIA reported 58–60 °C. The app now reads GPU 0 through the driver's NVML library first and falls back to Dell WMI. The main window, tray and fail-safe share the same reading. If neither source returns a valid temperature, the UI shows `--` and the existing missing-temperature protection applies.

The mode buttons and Fail-safe checkbox have explicit dark-theme indicators. CPU sensing and fan control still use Dell WMI. The NVML preference applies on all models running this fork. Only the single-NVIDIA-GPU configuration above was tested on hardware.

### Run on Windows

Exit any running copy first. From the repository root, use Python 3.12 in an elevated PowerShell window for WMI access.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src\tcc-g15.py
```

To build the Windows executable with the checkbox image included, run these commands from the same directory.

```powershell
.\.venv\Scripts\python.exe -m pip install pyinstaller
.\.venv\Scripts\python.exe -m PyInstaller g15-5510.spec
```

Keep `dist\tcc-g15\tcc-g15.exe` together with its `_internal` folder.

## Upstream project notes

Open-source alternative to AWCC*

[Original releases](https://github.com/AlexIII/tcc-g15/releases) do not include the 5510 changes above.

<img src="./screen-1.png" alt="Screenshot 1" width="600" />

<img src="./screen-2.png" alt="Screenshot 2" width="170" />

<br/>

> Liked the app? Glad you did! 😸 Help by spreading the word 🚀 and leaving the project a star ⭐

> Didn't work out for you? Please report the problem by creating an [issue](https://github.com/AlexIII/tcc-g15/issues). Feedback is always welcome!

**AWCC - "Alienware Control Center" is an app for thermal control that Dell ships with their G-series notebooks.*

## Target Platform

OS: Windows 10/11.

Supported models (as reported by the users):
- Dell G15: 5511, 5515, 5520, 5525, 5530, 5535, 5590
- Dell Alienware m16 R1
- Dell G3 3590, G3 15 3500
- Dell Alienware 16X Aurora
- Dell Alienware 18 Area-51 AA18250

May also work on other Dell G15 / Alienware laptops.

Please report if it worked / didn't work for you. Your feedback is highly appreciated.

## What It Can Do

- ✔️ Switch thermal mode between G-mode, Balanced, and Custom
- ✔️ Show GPU/CPU temperature and fan speed
- ✔️ Semi-manual fan speed control
- ✔️ Option to automatically enable G-mode when GPU/CPU temperature reaches critical
- ✔️ Support for keyboard G-mode hotkey

## UI hints

- The white dots ("stars") in the corners of the tray icon indicate current G mode state.

    <img src="./g_off.png" alt="g_off" width="40" align="center" />
    G mode is Off
    <br>
    <img src="./g_on.png" alt="g_on" width="40" align="center" />
    G mode is On

- Hover mouse pointer over a UI element to see its description

## Limitations

- Requires admin system privileges (to access WMI interface)
- Manual fan control is not *really* manual. If you set fan speed too low, the BIOS will take over and raise the fan speed automatically when the GPU/CPU temperature reaches a certain point to prevent overheating.
- **"Autorun on startup" feature may not work for you.** The autorun adds a task to the Windows Task Scheduler that should start the app on first sign-in after a reboot, but it may fail to run the app due to the system's security policy. You can try other approaches to make the app autostart on your system. [Check out this issue.](https://github.com/AlexIII/tcc-g15/issues/7)
- On rare occasions, the driver may report bogus GPU temperature. [See this issue.](https://github.com/AlexIII/tcc-g15/issues/9)
- Switching the thermal mode to "G-mode" and back **may result in a second-long system-wide freeze** (at the exact moment when the switch is happening). This is a known issue with Dell's thermal control interface. Cannot be fixed. Make sure to disable the fail-safe feature if you don't want the app to switch the thermal mode automatically.

## Why AWCC is BAD

- ❌ AWCC has no in-program option to enable/disable G-mode
- ❌ AWCC manual fan control is broken at this moment
- ❌ AWCC is a bulky, slow, and visually noisy app that can't even handle basic functions
- ❌ [AWCC is spying on you](#about-the-awcc-telemetry)
- ❌ AWCC sometimes randomly crashes and throws crash reports

If this alternative works out for you, you can safely remove from your PC:

- Alieanware CC Components
- Alieanware Command Center Suite
- Alieanware OC Controls

## How It Works

It is a PySide6-based GUI for the WMI Dell thermal control interface.

I have somewhat documented my findings on the WMI [here](WMI-AWCC-doc.md).

## About the AWCC Telemetry

I know it's probably not going to surprise anyone, given the times we're living in, 
but AWCC silently sends some telemetry without the possibility of opting out.

The telemetry is being sent to these URLs:

```
https://tm-sdk.platinumai.net
https://qa-external-tm.plawebsvc01.net
```

## Credits

Big thanks to the amazing people who have contributed to the project:
- @AprDeci for code / new features
- @T7imal, @cemkaya-mpi, @THSLP13, @Terryxtl for testing and debugging
- @Dtwpurple, @WinterholdPrime, @Dhia-zorai, @fraPCI for compatibility reports

## Changelog

- 1.6.5
  - Update dependencies (dev)
  - Update imports (dev)
  - Fix: handle incompatible mode settings (dev)

- 1.6.4
  - Fix: do not limit displayed RPM value

- 1.6.3
  - Add tray icon tooltip (show current temperatures, fan speeds, thermal mode)
  - Add tray icon G mode indication
  - Add switching thermal mode from tray context menu
  - Fix: adaptive tray icon size (fixes blurry tray icon on high resolution screens)
  - Fix: faster app startup

- 1.6.2
    - Show GPU/CPU model in the app (fixed from 1.6.1)
    - Small bug fixes

- 1.6.0
  - Add support for keyboard G-mode hotkey

- 1.5.4
  - Fix saving settings on app abnormal exit (system shutdown, etc)
  - Fix reset to default settings

- 1.5.3
  - Add trigger delay for fail-safe to smooth-out temp spikes

## License

© github.com/AlexIII

GPL v3
