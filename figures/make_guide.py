"""Render an offline, stepwise worked diagram or read it as a six-frame GIF."""
from argparse import ArgumentParser
import json
from pathlib import Path
from textwrap import wrap

from PIL import Image, ImageDraw, ImageFont

PAPER = "#fcf8f1"
INK = "#192d39"
TEAL = "#14716e"
OCHRE = "#9c522b"
NEUTRAL = "#e9e5db"

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Worked proof guide</title>
<style>
:root{background:#fcf8f1;color:#192d39;font:1rem/1.5 system-ui,sans-serif}
*{box-sizing:border-box}
main{max-width:58rem;margin:auto;padding:clamp(1rem,4vw,3rem)}
h1{font-size:clamp(1.7rem,5vw,3rem);letter-spacing:-.04em;line-height:1.1}
label{font-weight:700}select{font:inherit;max-width:100%;margin-left:.4rem;padding:.3rem;background:white;color:inherit}
#diagram{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;margin:1.2rem 0}
article{min-width:0;border-radius:.65rem;padding:.85rem;background:#e9e5db}
article:nth-child(2){background:#14716e;color:white}article:nth-child(3){background:#9c522b;color:white}
strong,small{display:block}small{min-height:2.5em}
p{max-width:47rem}
@media(max-width:30rem){#diagram{grid-template-columns:1fr}small{min-height:0}}
</style>
</head>
<body>
<main><h1 id="title"></h1>
<label for="stage">Worked step <select id="stage"></select></label>
<section id="diagram" aria-live="polite" aria-label="Worked diagram"></section>
<p id="note"></p>
</main>
<script>
"use strict";
const data = __DATA__;
const title = document.getElementById("title");
const stage = document.getElementById("stage");
const diagram = document.getElementById("diagram");
const note = document.getElementById("note");
title.textContent = data.title;
for (const [i, item] of data.stages.entries()) {
  const option = document.createElement("option");
  option.value = i;
  option.textContent = item.heading;
  stage.append(option);
}
stage.value = "0";
function redraw() {
  const item = data.stages[Number(stage.value)];
  diagram.replaceChildren();
  for (const [heading, value] of item.cards) {
    const card = document.createElement("article");
    const name = document.createElement("strong");
    const formula = document.createElement("small");
    name.textContent = heading;
    formula.textContent = value;
    card.append(name, formula);
    diagram.append(card);
  }
  note.textContent = item.note;
}
stage.addEventListener("change", redraw);
redraw();
</script>
</body>
</html>
"""


def frame(title, item, regular, bold):
    image = Image.new("RGB", (1000, 424), PAPER)
    draw = ImageDraw.Draw(image)

    def text(x, y, value, size, color=INK, strong=False):
        font = ImageFont.truetype(bold if strong else regular, size)
        draw.text((x, y), value, font=font, fill=color)

    text(32, 25, title, 31, strong=True)
    text(34, 83, item["heading"], 23, TEAL)
    for index, (heading, value) in enumerate(item["cards"]):
        x = 35 + index * 316
        color = [NEUTRAL, TEAL, OCHRE][index]
        ink = INK if index == 0 else "white"
        draw.rounded_rectangle((x, 137, x + 298, 282), 12, fill=color)
        text(x + 15, 151, heading, 22, ink, strong=True)
        for line, phrase in enumerate(wrap(value, 24)):
            text(x + 15, 195 + line * 27, phrase, 21, ink)
    for line, phrase in enumerate(wrap(item["note"], 86)):
        text(36, 317 + line * 29, phrase, 21)
    return image


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--font", required=True)
    parser.add_argument("--bold", required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    data = json.loads((root / "stages.json").read_text())
    frames = [frame(data["title"], item, args.font, args.bold) for item in data["stages"]]
    frames[0].save(root / "guide.gif", save_all=True, append_images=frames[1:], duration=2100, loop=0, optimize=False)
    source = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    (root / "explore.html").write_text(HTML.replace("__DATA__", source))
