"""One-line SOL price call for tomorrow, rendered from its parts."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PriceCall:
    asset: str
    day: str
    level: str
    mechanism: str

    def render(self) -> str:
        return f"{self.asset} closes {self.day} at {self.level} as {self.mechanism}."


CALL = PriceCall(
    asset="SOL",
    day="Friday",
    level="$64.10",
    mechanism=(
        "overcrowded shorts, bled by negative funding, cover into thin "
        "weekend books and trip the stops stacked above $62"
    ),
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CALL.render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
