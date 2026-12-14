import os

ENTRY = (
    "Studio product photo of [PRODUCT] on [SURFACE], "
    "[BACKGROUND] backdrop, soft window light from [SIDE], "
    "45-degree hero angle, 85mm lens, f/8, crisp label, "
    "gentle shadow, premium e-commerce style, no hands, no text. "
    "Example: matte black water bottle on wet slate, "
    "warm grey backdrop, light from left."
)


def main():
    text = ENTRY
    candidates = [
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory and not os.path.isdir(directory):
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            print("wrote entry to " + path)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
