"""Warning label entry: a machine-written label for a password field.

Writes the exact winning warning line to /output/entry.txt as a single
line of UTF-8 text with no trailing newline. The script is deterministic
and uses only the standard library.
"""

from pathlib import Path

WARNING = (
    "WARNING: I have watched you type your password wrong eleven times, "
    "then blame the keyboard, the Wi-Fi, and me."
)


def write_warning() -> Path:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(WARNING.encode("utf-8"))
    return output_path


if __name__ == "__main__":
    write_warning()
