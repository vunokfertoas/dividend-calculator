import argparse, json
from .core import project

def main(argv=None):
    p = argparse.ArgumentParser(prog="dividend-calculator")
    sub = p.add_subparsers(dest="cmd")
    c = sub.add_parser("calc", help="project dividend income")
    c.add_argument("--price", type=float, required=True)
    c.add_argument("--dividend", type=float, required=True, help="annual dividend per share")
    c.add_argument("--growth", type=float, default=0.05)
    c.add_argument("--years", type=int, default=10)
    c.add_argument("--shares", type=float, default=100)
    c.add_argument("--tax", type=float, default=0.0, help="withholding/tax rate 0-1")
    c.add_argument("--no-drip", action="store_true")
    a = p.parse_args(argv)
    if a.cmd == "calc":
        out = project(a.price, a.dividend, a.growth, a.years, a.shares, drip=not a.no_drip, tax=a.tax)
        print(json.dumps(out, indent=2))
    else:
        p.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
