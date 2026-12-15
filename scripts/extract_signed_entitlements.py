#!/usr/bin/env python3
"""Read XML/binary entitlement plist from an embedded Mach-O code signature.

Does not alter the executable or its signature. codesign --verify is also
required separately by build.sh.
"""
import pathlib
import plistlib
import struct
import sys

CSMAGIC_EMBEDDED_SIGNATURE = 0xFADE0CC0
CSMAGIC_EMBEDDED_ENTITLEMENTS = 0xFADE7171
CSMAGIC_EMBEDDED_DER_ENTITLEMENTS = 0xFADE7172
CSSLOT_ENTITLEMENTS = 5
LC_CODE_SIGNATURE = 0x1D


def extract(raw):
    if len(raw) < 32:
        raise ValueError("Mach-O is too short")
    magic = raw[:4]
    if magic == bytes.fromhex("cffaedfe"):
        endian, is64 = "<", True
    elif magic == bytes.fromhex("cefaedfe"):
        endian, is64 = "<", False
    elif magic == bytes.fromhex("feedfacf"):
        endian, is64 = ">", True
    elif magic == bytes.fromhex("feedface"):
        endian, is64 = ">", False
    else:
        raise ValueError("unsupported Mach-O magic")
    ncmds = struct.unpack_from(endian + "I", raw, 16)[0]
    pos = 32 if is64 else 28
    signature = None
    for _ in range(ncmds):
        if pos + 8 > len(raw):
            raise ValueError("truncated Mach-O load command")
        cmd, size = struct.unpack_from(endian + "II", raw, pos)
        if size < 8 or pos + size > len(raw):
            raise ValueError("invalid load command")
        if cmd == LC_CODE_SIGNATURE:
            if size < 16:
                raise ValueError("invalid signature command")
            offset, length = struct.unpack_from(endian + "II", raw, pos + 8)
            if offset + length > len(raw):
                raise ValueError("truncated signature")
            signature = raw[offset:offset + length]
            break
        pos += size
    if signature is None or len(signature) < 12:
        raise ValueError("no embedded code signature")
    magic, length, count = struct.unpack_from(">III", signature, 0)
    if magic != CSMAGIC_EMBEDDED_SIGNATURE or length > len(signature):
        raise ValueError("invalid signature superblob")
    if 12 + count * 8 > length:
        raise ValueError("invalid superblob index")
    for i in range(count):
        kind, offset = struct.unpack_from(">II", signature, 12 + i * 8)
        if kind != CSSLOT_ENTITLEMENTS:
            continue
        if offset + 8 > length:
            raise ValueError("truncated entitlements")
        blob_magic, blob_size = struct.unpack_from(">II", signature, offset)
        if blob_magic != CSMAGIC_EMBEDDED_ENTITLEMENTS or blob_size < 8 or offset + blob_size > length:
            raise ValueError("invalid entitlements blob")
        content = signature[offset + 8:offset + blob_size]
        parsed = plistlib.loads(content)
        if not isinstance(parsed, dict):
            raise ValueError("entitlements are not a dictionary")
        return content
    raise ValueError("no XML entitlement slot in signature")


if __name__ == "__main__":
    try:
        source, output = sys.argv[1:3]
        pathlib.Path(output).write_bytes(extract(pathlib.Path(source).read_bytes()))
    except (ValueError, OSError, IndexError, plistlib.InvalidFileException) as exc:
        print(f"signed entitlement extraction failed: {exc}", file=sys.stderr)
        sys.exit(1)
