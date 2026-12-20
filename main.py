import glob
import os


def solve(data):
    total = 0
    for token in data.split():
        if token[-1] in (48, 50, 52, 54, 56):
            value = int(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for path in sorted(glob.glob(os.path.join(input_dir, "*.in"))):
        with open(path, "rb") as handle:
            answer = solve(handle.read())
        name = os.path.basename(path)[:-3] + ".out"
        with open(os.path.join(output_dir, name), "w") as handle:
            handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
