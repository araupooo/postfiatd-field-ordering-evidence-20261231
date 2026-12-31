# Synthetic model of canonical serialization field ordering.
# It does not execute postfiatd. Rules modeled from pinned source cited in REPORT.md.
import hashlib

PIN = "0085a1ff885d6a446369cf73a4430f75af22be55"
MAX_VL = 918744

def field_code(type_code, field_index):
    return (type_code << 16) | field_index

def field_id(type_code, field_index):
    if not (0 < type_code < 256 and 0 < field_index < 256):
        raise ValueError("field id out of range")
    if type_code < 16:
        if field_index < 16:
            return [(type_code << 4) | field_index]
        return [type_code << 4, field_index]
    if field_index < 16:
        return [field_index, type_code]
    return [0, type_code, field_index]

def vl_prefix(length):
    if length < 0:
        raise ValueError("negative length")
    if length <= 192:
        return [length]
    if length <= 12480:
        rest = length - 193
        return [193 + (rest >> 8), rest & 255]
    if length <= MAX_VL:
        rest = length - 12481
        return [241 + (rest >> 16), (rest >> 8) & 255, rest & 255]
    raise ValueError("length exceeds maxVLLength")

def decode_vl(prefix):
    if prefix[0] <= 192:
        return prefix[0]
    if prefix[0] <= 240:
        return 193 + ((prefix[0] - 193) << 8) + prefix[1]
    if prefix[0] <= 254:
        return 12481 + ((prefix[0] - 241) << 16) + (prefix[1] << 8) + prefix[2]
    raise ValueError("invalid vl prefix")

def serialize(fields):
    out = bytearray()
    for type_code, field_index, value in sorted(fields, key=lambda f: field_code(f[0], f[1])):
        out.extend(field_id(type_code, field_index))
        if type_code == 7:
            out.extend(vl_prefix(len(value)))
        out.extend(value)
    return bytes(out)

def raises(fn):
    try:
        fn()
    except ValueError:
        return True
    return False

CASES = [
    ("F01", lambda: field_code(2, 4), 131076),
    ("F02", lambda: field_code(6, 1), 393217),
    ("F03", lambda: sorted([(6, 1), (2, 20), (2, 4)], key=lambda f: field_code(f[0], f[1])), [(2, 4), (2, 20), (6, 1)]),
    ("F04", lambda: sorted([(2, 20), (2, 4)], key=lambda f: field_code(f[0], f[1])), [(2, 4), (2, 20)]),
    ("F05", lambda: sorted([(3, 1), (2, 255)], key=lambda f: field_code(f[0], f[1])), [(2, 255), (3, 1)]),
    ("F06", lambda: field_id(2, 4), [36]),
    ("F07", lambda: field_id(15, 15), [255]),
    ("F08", lambda: field_id(16, 15), [15, 16]),
    ("F09", lambda: field_id(15, 16), [240, 16]),
    ("F10", lambda: field_id(16, 16), [0, 16, 16]),
    ("F11", lambda: field_id(1, 1), [17]),
    ("F12", lambda: field_id(7, 20), [112, 20]),
    ("F13", lambda: field_id(19, 2), [2, 19]),
    ("F14", lambda: field_id(19, 20), [0, 19, 20]),
    ("F15", lambda: raises(lambda: field_id(0, 1)), True),
    ("F16", lambda: raises(lambda: field_id(2, 256)), True),
    ("V01", lambda: vl_prefix(0), [0]),
    ("V02", lambda: vl_prefix(192), [192]),
    ("V03", lambda: vl_prefix(193), [193, 0]),
    ("V04", lambda: vl_prefix(449), [194, 0]),
    ("V05", lambda: vl_prefix(12480), [240, 255]),
    ("V06", lambda: vl_prefix(12481), [241, 0, 0]),
    ("V07", lambda: vl_prefix(918744), [254, 212, 23]),
    ("V08", lambda: raises(lambda: vl_prefix(918745)), True),
    ("V09", lambda: decode_vl([240, 255]), 12480),
    ("V10", lambda: decode_vl([241, 0, 0]), 12481),
    ("S01", lambda: serialize([(6, 1, b"\x01"), (2, 4, b"\x02")]).hex(), "24026101"),
    ("S02", lambda: serialize([(2, 4, b"\x02"), (6, 1, b"\x01")]) == serialize([(6, 1, b"\x01"), (2, 4, b"\x02")]), True),
    ("S03", lambda: serialize([(7, 20, b"ab")]).hex(), "7020026162"),
    ("S04", lambda: [len(vl_prefix(n)) for n in (0, 192, 193, 12480, 12481, 918744)], [1, 1, 2, 2, 3, 3]),
]

def main():
    lines = ["pin=" + PIN, "model=field-ordering synthetic; postfiatd not executed"]
    passed = 0
    for case_id, fn, expected in CASES:
        got = fn()
        ok = got == expected
        passed += 1 if ok else 0
        lines.append("%s %s expected=%r got=%r" % (case_id, "PASS" if ok else "FAIL", expected, got))
    lines.append("cases=%d passed=%d failed=%d" % (len(CASES), passed, len(CASES) - passed))
    digest = hashlib.sha256(("\n".join(lines) + "\n").encode()).hexdigest()
    lines.append("results_sha256=" + digest)
    lines.append("HARNESS OK" if passed == len(CASES) else "HARNESS FAIL")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
