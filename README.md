# kernel-6.18 — lmi 主线适配材料

维护：fuzhi。目标：Redmi K30 Pro / POCO F2 Pro（lmi / SM8250）。

采用主线 Linux 驱动、lmi 设备树与后续用户态 HAL 桥接路线，参考 [elish 工程](https://github.com/Lw5959/xiaomi-elish-linux-6.18)。本仓库是适配 overlay，**不包含完整 Linux 源码树，也不是可直接刷入的产品**。

## 当前状态

- DTS 和完整配置从本地历史 Linux 6.18.0 实验归档恢复，均为实验输入。
- 历史 DTB 编译成功不代表驱动齐全。面板 `xiaomi,lmi-ams667uu01`、触摸 `focaltech,ft3518`、诊断 `xiaomi,lmi-sdx55m-esoc-diag` 等必须逐项核查，当前仓库未提供对应新驱动。
- 旧混合 BSP Image 曾在 QEMU virt 进入 initramfs；该结果不验证此主线 overlay。lmi 真机旧实验仍回 fastboot，未确认进入 initramfs。
- 首阶段目标是正确的 ABL/DTB 交接和最小 initramfs USB 日志，不承诺 HyperOS 开机。
- lmi 为 A-only，历史备份使用 Android boot header v2。不得直接复制 elish 的 A/B、vendor_boot 或 boot v3 刷机步骤。

## 构建

先自行准备 kernel.org Linux **6.18.0** 源码和 LLVM，再执行：

```sh
KERNEL_SRC=/absolute/path/linux-6.18 ./scripts/build-mainline.sh
```

脚本将 overlay 复制到指定源码树，并在本仓库 out/ 构建；不会刷写设备。默认 4 线程，最多 12，不修改宿主机资源上限。当前配置是历史全量配置，**尚未在本仓库状态下重新验证**。

## 启动镜像

`scripts/inspect-boot.py boot.img` 只读检查 header v0–v2，输出载荷 SHA256、ARM64 Image 头和串联 FDT 列表，不使用 magiskboot 的自动 kernel_dtb 分割结果作为截断证据。

不提供一键刷机脚本。boot、DTBO、密钥与固件需要从本人设备合法取得并独立备份；不把设备镜像或凭据提交到此仓库。KSU/SUSFS 的后续集成必须单独验证，当前 overlay 不宣称包含。

## 来源与许可

见 [PROVENANCE.md](docs/PROVENANCE.md)。Linux 上游文件及第三方改动保留各自许可；没有用本仓库说明替第三方材料重新授权。
