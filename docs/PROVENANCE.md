# 来源与已知限制

- 历史 lmi DTS：本地 `/root/linux-6.18` 实验树删除前归档，原始内容 SHA256 `dd9c4faef11ce10a2692bc4c7b7cb1cc5fc2e1e8effbb32dac1b1e6a7514809c`。该文件缺少完整作者/上游提交链；不声称为 MiCode 官方发布或已上游合入，后续需追溯并补齐。
- 完整配置：同一 Linux 6.18.0 实验归档。不是 elish 配置，也不是 Venus 下游配置。
- `scripts/build-mainline.sh` 与 `scripts/inspect-boot.py`：fuzhi 项目的构建/只读诊断工具，SPDX GPL-2.0-only。
- 参考：https://github.com/Lw5959/xiaomi-elish-linux-6.18 、https://github.com/ClEirayiya/MI10U_5.15 、https://github.com/ccc007ccc/sm8250-xiaomi-lmi-boot 。未直接复制这些工程的脚本或固件。
- 下一步：核对 lmi ABL 对 /memory、/soc、board-id、DTB symbols/overlay 及保留内存的实际要求；不能把 elish 固定地址直接移到 lmi。建立 USB 日志后再适配显示/触摸/HAL。
