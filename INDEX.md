# Claim index

Pinned upstream commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Model only: harness.py does not execute postfiatd.

| Claim | Case | Expected | Source |
|---|---|---|---|
| field_code packs type above field index | F01 | 131076 | include/xrpl/protocol/SField.h:113-124 |
| type-major then field-index sort | F03 | [(2, 4), (2, 20), (6, 1)] | include/xrpl/protocol/SField.h:113-124 |
| single-byte field ID, both codes below 16 | F06 | [36] | src/libxrpl/protocol/Serializer.cpp:125-158 |
| boundary 15/15 single byte | F07 | [255] | src/libxrpl/protocol/Serializer.cpp:125-158 |
| high type, low field: field byte then type byte | F08 | [15, 16] | src/libxrpl/protocol/Serializer.cpp:125-158 |
| low type, high field: shifted type byte then field byte | F09 | [240, 16] | src/libxrpl/protocol/Serializer.cpp:125-158 |
| both codes high: zero byte, type, field | F10 | [0, 16, 16] | src/libxrpl/protocol/Serializer.cpp:125-158 |
| VECTOR256 type 19, low field | F13 | [2, 19] | include/xrpl/protocol/SField.h:60-99 |
| VL prefix at 192 is one byte | V02 | [192] | src/libxrpl/protocol/Serializer.cpp:225-257 |
| VL prefix at 193 is two bytes | V03 | [193, 0] | src/libxrpl/protocol/Serializer.cpp:225-257 |
| VL prefix at 12480 is two bytes | V05 | [240, 255] | src/libxrpl/protocol/Serializer.cpp:225-257 |
| VL prefix at 12481 is three bytes | V06 | [241, 0, 0] | src/libxrpl/protocol/Serializer.cpp:225-257 |
| VL prefix at max 918744 | V07 | [254, 212, 23] | src/libxrpl/protocol/Serializer.cpp:225-257 |
| VL length 918745 rejected | V08 | True | src/libxrpl/protocol/Serializer.cpp:225-257 |
| serialization sorted hex | S01 | 24026101 | include/xrpl/protocol/SField.h:113-124 |
| input order does not change serialization | S02 | True | include/xrpl/protocol/SField.h:113-124 |
| VL field serialization hex | S03 | 7014026162 | src/libxrpl/protocol/Serializer.cpp:225-257 |
| prefix widths across boundaries | S04 | [1, 1, 2, 2, 3, 3] | src/libxrpl/protocol/Serializer.cpp:259-272 |

All 30 cases (F01-F16, V01-V10, S01-S04) are in harness.py; unedited output
is logs/harness.log and full SHA-256 hashes are in MANIFEST.sha256.
