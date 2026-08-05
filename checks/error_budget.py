import argparse


parser = argparse.ArgumentParser()
parser.add_argument("--target", type=float, default=0.88)
parser.add_argument("--total", type=int, required=True)
parser.add_argument("--failed", type=int, required=True)
args = parser.parse_args()

allowed = int(args.total * (1 - args.target))
left = allowed - args.failed

print(f"target: {args.target}")
print(f"total answers: {args.total}")
print(f"allowed bad answers: {allowed}")
print(f"actual bad answers: {args.failed}")
print(f"budget left: {left}")

if left < 0:
    print("decision: freeze")
    raise SystemExit(1)

print("decision: ship")
