#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Read-only Android boot v0-v2 payload inspector."""
import hashlib
import json
import struct
import sys
from pathlib import Path

def inspect(path):
    b = Path(path).read_bytes()
    if len(b) < 1632 or b[:8] != b"ANDROID!":
        raise ValueError("Not a supported Android boot image")
    ks, ka, rs, ra, ss, sa, tags, page, version = struct.unpack_from("<9I", b, 8)
    if version > 2 or page < 2048 or page > 65536 or page & (page - 1):
        raise ValueError("Requires Android boot header v0-v2 and valid page size")
    align = lambda n: (n + page - 1) // page * page
    spans = [("kernel", page, ks), ("ramdisk", page + align(ks), rs),
             ("second", page + align(ks) + align(rs), ss)]
    end = spans[-1][1] + align(ss)
    if version >= 1:
        rec_size, rec_offset, header_size = struct.unpack_from("<IQI", b, 1632)
        if header_size > page:
            raise ValueError("Header exceeds page")
        if rec_size:
            spans.append(("recovery_dtbo", rec_offset, rec_size))
            end = rec_offset + align(rec_size)
    if version == 2:
        size, addr = struct.unpack_from("<IQ", b, 1648)
        spans.append(("dtb", end, size))
    result = {"file": Path(path).name, "size": len(b), "sha256": hashlib.sha256(b).hexdigest(),
              "header_version": version, "page_size": page,
              "addresses": {"kernel": hex(ka), "ramdisk": hex(ra), "second": hex(sa), "tags": hex(tags)}, "payloads": {}}
    for name, offset, size in spans:
        if offset + size > len(b):
            raise ValueError(name + " exceeds image")
        d = b[offset:offset + size]
        item = {"offset": offset, "size": size, "sha256": hashlib.sha256(d).hexdigest()}
        if name == "kernel" and len(d) >= 64 and d[56:60] == b"ARMd":
            item["arm64"] = {"text_offset": hex(struct.unpack_from("<Q", d, 8)[0]),
                              "image_size": struct.unpack_from("<Q", d, 16)[0]}
        if name == "dtb":
            pos = 0
            trees = []
            while pos < len(d):
                if len(d) - pos < 40 or d[pos:pos + 4] != bytes.fromhex("d00dfeed"):
                    raise ValueError("Unexpected bytes in DTB list at " + str(pos))
                h = struct.unpack_from(">10I", d, pos)
                n = h[1]
                if n < 40 or pos + n > len(d) or h[2] >= n or h[3] >= n:
                    raise ValueError("Invalid FDT bounds")
                trees.append({"offset": pos, "size": n})
                pos += n
            item["trees"] = trees
        result["payloads"][name] = item
    return result

if __name__ == "__main__":
    try:
        print(json.dumps(inspect(sys.argv[1]), indent=2))
    except (ValueError, OSError, IndexError, struct.error) as exc:
        sys.exit(str(exc))
