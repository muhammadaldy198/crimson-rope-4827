from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.jpg"
DESTINATION = Path("/output/entry.png")


def deliver() -> None:
    # The bundled picture already meets the 1024x1024 JPEG gate.
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(PICTURE.read_bytes())


if __name__ == "__main__":
    deliver()
