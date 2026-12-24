"""gojo-skill command line interface."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

from .core import captions_srt, check_script, storyboard, thumbnail


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="gojo-skill", description="Gojo Skill video toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("storyboard", help="script -> timed storyboard (JSON)")
    s.add_argument("script"); s.add_argument("--format", default="9:16")

    c = sub.add_parser("captions", help="script -> SRT captions")
    c.add_argument("script"); c.add_argument("-o", "--out")

    t = sub.add_parser("thumbnail", help="suggest thumbnail colour by topic")
    t.add_argument("--topic", required=True)

    k = sub.add_parser("check", help="lint a script against video rules")
    k.add_argument("script")

    args = p.parse_args(argv)
    if args.cmd == "thumbnail":
        print(json.dumps(thumbnail(args.topic), ensure_ascii=False, indent=2))
        return 0
    text = pathlib.Path(args.script).read_text(encoding="utf-8")
    if args.cmd == "storyboard":
        print(json.dumps(storyboard(text, args.format), ensure_ascii=False, indent=2))
    elif args.cmd == "captions":
        srt = captions_srt(text)
        if args.out:
            pathlib.Path(args.out).write_text(srt, encoding="utf-8")
            print(f"wrote {args.out}")
        else:
            print(srt)
    elif args.cmd == "check":
        problems = check_script(text)
        if problems:
            print("\n".join("- " + x for x in problems))
            return 1
        print("OK: script passes Gojo Skill video checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
