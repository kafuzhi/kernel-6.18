#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-only
set -euo pipefail
root=$(cd -- "$(dirname -- "$0")/.." && pwd)
: "${KERNEL_SRC:?Set KERNEL_SRC to a prepared Linux 6.18.0 source tree}"
src=$(realpath -- "$KERNEL_SRC")
jobs=${JOBS:-4}
[[ "$jobs" =~ ^[0-9]+$ ]] && ((jobs >= 1 && jobs <= 12)) || { echo "JOBS must be 1..12" >&2; exit 1; }
version=$(make -s -C "$src" kernelversion)
[[ "$version" == 6.18 || "$version" == 6.18.0 ]] || { echo "Historical overlay expects Linux 6.18.0, found $version" >&2; exit 1; }
[[ ! -e "$root/out/.config" ]] || { echo "out/.config exists; use a fresh output directory" >&2; exit 1; }
cp "$root/arch/arm64/boot/dts/qcom/sm8250-xiaomi-lmi.dts" "$src/arch/arm64/boot/dts/qcom/"
mkdir -p "$root/out"
cp "$root/configs/lmi-6.18.0-historical.config" "$root/out/.config"
export KBUILD_BUILD_USER=fuzhi KBUILD_BUILD_HOST=fuzhi
make -C "$src" O="$root/out" ARCH=arm64 LLVM=1 olddefconfig
make -C "$src" O="$root/out" ARCH=arm64 LLVM=1 -j"$jobs" Image qcom/sm8250-xiaomi-lmi.dtb
sha256sum "$root/out/arch/arm64/boot/Image" "$root/out/arch/arm64/boot/dts/qcom/sm8250-xiaomi-lmi.dtb"
