"""Generate an industrial HMI start button as SVG.

The repository does not depend on a third-party drawing package, so this file
keeps a tiny SVG helper in-tree and writes a deterministic asset.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


OUTFILE = Path(__file__).with_name("industrial_start_button.svg")


@dataclass(frozen=True)
class Stop:
    offset: str
    color: str
    opacity: float | None = None


class Svg:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.defs: list[str] = []
        self.body: list[str] = []

    def linear_gradient(
        self,
        gradient_id: str,
        x1: str,
        y1: str,
        x2: str,
        y2: str,
        stops: list[Stop],
    ) -> None:
        stop_markup = "\n".join(
            f'      <stop offset="{stop.offset}" stop-color="{stop.color}"'
            + (
                f' stop-opacity="{stop.opacity:g}"'
                if stop.opacity is not None
                else ""
            )
            + " />"
            for stop in stops
        )
        self.defs.append(
            f'    <linearGradient id="{gradient_id}" x1="{x1}" y1="{y1}" '
            f'x2="{x2}" y2="{y2}">\n{stop_markup}\n    </linearGradient>'
        )

    def radial_gradient(self, gradient_id: str, stops: list[Stop]) -> None:
        stop_markup = "\n".join(
            f'      <stop offset="{stop.offset}" stop-color="{stop.color}"'
            + (
                f' stop-opacity="{stop.opacity:g}"'
                if stop.opacity is not None
                else ""
            )
            + " />"
            for stop in stops
        )
        self.defs.append(
            f'    <radialGradient id="{gradient_id}" cx="50%" cy="35%" r="70%">\n'
            f"{stop_markup}\n"
            "    </radialGradient>"
        )

    def filter_shadow(self) -> None:
        self.defs.append(
            """    <filter id="panelShadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="7" stdDeviation="5" flood-color="#05070a" flood-opacity="0.55" />
    </filter>"""
        )
        self.defs.append(
            """    <filter id="buttonGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>"""
        )

    def rect(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        *,
        rx: int = 0,
        fill: str,
        stroke: str | None = None,
        stroke_width: int = 1,
        extra: str = "",
    ) -> None:
        stroke_part = (
            f' stroke="{stroke}" stroke-width="{stroke_width}"' if stroke else ""
        )
        self.body.append(
            f'  <rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'rx="{rx}" fill="{fill}"{stroke_part}{extra} />'
        )

    def circle(
        self,
        cx: int,
        cy: int,
        r: int,
        *,
        fill: str,
        stroke: str | None = None,
        stroke_width: int = 1,
        extra: str = "",
    ) -> None:
        stroke_part = (
            f' stroke="{stroke}" stroke-width="{stroke_width}"' if stroke else ""
        )
        self.body.append(
            f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"'
            f"{stroke_part}{extra} />"
        )

    def line(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        *,
        stroke: str,
        stroke_width: int = 1,
        opacity: float = 1,
    ) -> None:
        self.body.append(
            f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{stroke}" stroke-width="{stroke_width}" '
            f'opacity="{opacity:g}" />'
        )

    def text(
        self,
        x: int,
        y: int,
        value: str,
        *,
        size: int,
        fill: str,
        weight: int = 600,
        anchor: str = "middle",
        opacity: float = 1,
    ) -> None:
        self.body.append(
            f'  <text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'font-family="Arial, Helvetica, sans-serif" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" opacity="{opacity:g}">{value}</text>'
        )

    def to_string(self) -> str:
        defs = "\n".join(self.defs)
        body = "\n".join(self.body)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" '
            f'height="{self.height}" viewBox="0 0 {self.width} {self.height}" '
            'role="img" aria-labelledby="title desc">\n'
            "  <title id=\"title\">Industrial HMI start button</title>\n"
            "  <desc id=\"desc\">A metal framed green start button for SCADA and industrial HMI screens.</desc>\n"
            "  <defs>\n"
            f"{defs}\n"
            "  </defs>\n"
            f"{body}\n"
            "</svg>\n"
        )


def build_button() -> str:
    svg = Svg(420, 180)
    svg.linear_gradient(
        "panel",
        "0%",
        "0%",
        "0%",
        "100%",
        [
            Stop("0%", "#59616d"),
            Stop("42%", "#2b3139"),
            Stop("100%", "#151a20"),
        ],
    )
    svg.linear_gradient(
        "panelEdge",
        "0%",
        "0%",
        "100%",
        "100%",
        [
            Stop("0%", "#c4ccd6"),
            Stop("45%", "#49515c"),
            Stop("100%", "#11161c"),
        ],
    )
    svg.radial_gradient(
        "greenFace",
        [
            Stop("0%", "#d7ffe0"),
            Stop("18%", "#65f08a"),
            Stop("58%", "#13a93e"),
            Stop("100%", "#05601f"),
        ],
    )
    svg.radial_gradient(
        "led",
        [
            Stop("0%", "#f0fff2"),
            Stop("32%", "#53ff7a"),
            Stop("100%", "#08772a"),
        ],
    )
    svg.filter_shadow()

    svg.rect(12, 12, 396, 156, rx=24, fill="url(#panelEdge)")
    svg.rect(
        22,
        22,
        376,
        136,
        rx=18,
        fill="url(#panel)",
        stroke="#0b0f14",
        stroke_width=2,
        extra=' filter="url(#panelShadow)"',
    )
    svg.rect(36, 38, 348, 104, rx=14, fill="#10151b", stroke="#68717c")

    # Bezel and face are separated so the pressed state can be derived later.
    svg.circle(132, 90, 58, fill="#070a0d", stroke="#a8b0b8", stroke_width=2)
    svg.circle(132, 90, 50, fill="#202a24", stroke="#050806", stroke_width=4)
    svg.circle(
        132,
        90,
        43,
        fill="url(#greenFace)",
        stroke="#b8ffd0",
        stroke_width=2,
        extra=' filter="url(#buttonGlow)"',
    )
    svg.circle(116, 72, 13, fill="#ffffff", extra=' opacity="0.32"')

    svg.text(132, 99, "START", size=22, fill="#f2fff4", weight=800)
    svg.line(223, 48, 223, 132, stroke="#59616b", opacity=0.55)

    svg.circle(258, 67, 11, fill="url(#led)", stroke="#0d2a15", stroke_width=2)
    svg.text(276, 72, "READY", size=14, fill="#b9f9c8", anchor="start", weight=700)
    svg.text(258, 111, "P-101", size=18, fill="#dce6ef", anchor="start", weight=700)
    svg.text(258, 132, "MOTOR START", size=13, fill="#91a0af", anchor="start")

    svg.rect(332, 54, 28, 72, rx=4, fill="#1c252e", stroke="#72808c")
    svg.line(339, 66, 353, 66, stroke="#93a0ad", stroke_width=2, opacity=0.8)
    svg.line(339, 82, 353, 82, stroke="#93a0ad", stroke_width=2, opacity=0.8)
    svg.line(339, 98, 353, 98, stroke="#93a0ad", stroke_width=2, opacity=0.8)
    svg.line(339, 114, 353, 114, stroke="#93a0ad", stroke_width=2, opacity=0.8)

    svg.text(210, 162, "INDUSTRIAL HMI CONTROL", size=11, fill="#7d8793", weight=600)
    return svg.to_string()


def main() -> None:
    OUTFILE.write_text(build_button(), encoding="utf-8")
    print(f"Wrote {OUTFILE}")


if __name__ == "__main__":
    main()
