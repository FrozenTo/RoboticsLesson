"""Add backward-compatible timestamps and clock sync to the AtomS3R firmware.

Run from RoboticsLesson repo root:
    python enable_atom_latency.py Nutilahendused/lab1/sketch_sep12a/src/main.cpp

Creates a .before-latency.bak backup once; does not upload firmware.
"""
from __future__ import annotations
from pathlib import Path
import sys


def enable(source: str) -> str:
    if 'PRINT_TS=%c,' in source and 'SYNC=%s,' in source:
        return source  # idempotent
    requirements = (
        '#include <cstring>',
        'if (strcmp(command, "GET_CHAR") == 0) {',
        'Serial.printf("PRINT=%c\\n", currentCharacter);',
    )
    for needle in requirements:
        if needle not in source:
            raise ValueError(f"Original firmware layout differs: missing {needle!r}. No changes made.")
    source = source.replace('#include <cstring>', '#include <cstring>\n#include <esp_timer.h>', 1)
    old = '''      if (strcmp(command, "GET_CHAR") == 0) {
        Serial.printf("CHAR=%c\\n", currentCharacter);
      }
      commandLength = 0;'''
    new = '''      if (strcmp(command, "GET_CHAR") == 0) {
        Serial.printf("CHAR=%c\\n", currentCharacter);
      } else if (strncmp(command, "SYNC=", 5) == 0) {
        // Two timestamps in the Atom's own microsecond clock.
        // PC uses the serial round trip to estimate its offset to this clock.
        const int64_t rxUs = esp_timer_get_time();
        const int64_t txUs = esp_timer_get_time();
        Serial.printf("SYNC=%s,%lld,%lld\\n", command + 5,
                      static_cast<long long>(rxUs),
                      static_cast<long long>(txUs));
      }
      commandLength = 0;'''
    if source.count(old) != 1:
        raise ValueError("Serial command parsing differs. No changes made.")
    source = source.replace(old, new, 1)
    old = '''    Serial.printf("PRINT=%c\\n", currentCharacter);'''
    new = '''    // Auxiliary timestamp does not replace the existing PRINT=<letter> event.
    const int64_t printedAtUs = esp_timer_get_time();
    Serial.printf("PRINT_TS=%c,%lld\\n", currentCharacter,
                  static_cast<long long>(printedAtUs));
    Serial.printf("PRINT=%c\\n", currentCharacter);'''
    if source.count(old) != 1:
        raise ValueError("Long-press handler differs. No changes made.")
    return source.replace(old, new, 1)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python enable_atom_latency.py PATH/TO/src/main.cpp")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"Not found: {path}")
    original = path.read_text(encoding="utf-8")
    modified = enable(original)
    if modified == original:
        print("Atom firmware already patched. No change.")
        return
    backup = path.with_name(path.name + '.before-latency.bak')
    if not backup.exists():
        backup.write_text(original, encoding="utf-8")
    path.write_text(modified, encoding="utf-8")
    print(f"Added TIME SYNC and PRINT_TS to: {path}")
    print(f"Backup at: {backup}")
    print("Next: build and upload the firmware in PlatformIO. Serial speed stays 115200.")


if __name__ == '__main__':
    main()
