# Field-ordering serialization evidence

Pinned upstream: postfiatorg/postfiatd commit 0085a1ff885d6a446369cf73a4430f75af22be55.
All results are synthetic model evidence from harness.py; postfiatd was not executed.

## Scope
Only canonical serialization field ordering: the type-code/field-code sort key,
low/high field-ID byte encoding, variable-length (VL) length-prefix boundaries,
and serialization equality/divergence under input reordering. Signing hashes,
field definitions beyond type codes, and value encodings are out of scope.

## Claims

1. Sort key packs type code above field index. `include/xrpl/protocol/SField.h:113-124`
   defines field_code; literal excerpt: `return (type << 16) | index;`
   Case F01 expected=131076 for type 2, field 4. Cases F02-F05 cover ordering:
   type-major, then field index within a type (model).
2. Type codes: STI_UINT16=1, STI_UINT32=2, STI_UINT64=3, STI_UINT128=4,
   STI_UINT256=5, STI_AMOUNT=6, STI_VL=7, STI_ACCOUNT=8, STI_OBJECT=14,
   STI_ARRAY=15, STI_UINT8=16, STI_VECTOR256=19.
   `include/xrpl/protocol/SField.h:60-99` (model inputs F06-F14).
3. Field-ID encoding quadrants and 15/16 boundaries:
   `src/libxrpl/protocol/Serializer.cpp:125-158` (addFieldID). Literal excerpts:
   `data_.push_back((type << 4) | name);`, `data_.push_back(type << 4);`,
   `data_.push_back(name);` (low type, high name), `data_.push_back(type);`
   (high type, low name), and `data_.push_back(0);` (both high).
   Case F09 expected=[240, 16] for type 15, field 16. Cases F06-F16 (model).
4. VL length prefix: 1 byte up to 192, 2 bytes up to 12480, 3 bytes up to
   maxVLLength 918744, rejected above. `src/libxrpl/protocol/Serializer.cpp:225-257`
   (addEncoded); literal excerpt: `else if (length <= maxVLLength)`. Widths are
   also stated by encodeLengthLength at `src/libxrpl/protocol/Serializer.cpp:259-272`.
   Case V05 expected=[240, 255] for length 12480. Cases V01-V10 (model).
5. Serialization equality/divergence (model only): sorting by field_code makes
   input order irrelevant (S01 hex 24026101, S02 True), a VL field carries its
   length prefix after the field ID (S03 hex 7020026162), and prefix widths
   transition 1,1,2,2,3,3 across the boundaries (S04).

## Reproduce
python3 harness.py
bash scripts/verify_upstream.sh
sha256sum -c MANIFEST.sha256

Logs in logs/ are unedited hosted-CI output; MANIFEST.sha256 lists full
64-hex SHA-256 hashes. ci-evidence.md states hosted-CI status honestly.
