import json, sys
from .schema import validate_record

def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv:
        print("usage: agent-eval validate <file.json> [...]"); return 2
    cmd, files = argv[0], argv[1:]
    if cmd != "validate":
        print(f"unknown command: {cmd}"); return 2
    ok = True
    for path in files:
        with open(path) as fh: record = json.load(fh)
        errors = validate_record(record)
        if errors:
            ok = False; print(f"{path}: INVALID"); [print(f"  - {e}") for e in errors]
        else:
            print(f"{path}: valid")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
