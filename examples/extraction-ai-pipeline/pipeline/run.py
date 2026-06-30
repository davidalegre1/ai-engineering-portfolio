import json
import sys

from pipeline.stages import run_pipeline


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python -m pipeline.run <html-or-text-file>")
        return 2
    result = run_pipeline(sys.argv[1])
    print(json.dumps(result.model_dump(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

