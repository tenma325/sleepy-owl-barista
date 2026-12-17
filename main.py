"""眠いフクロウのバリスタが、初めてのラテアートに挑む一枚。

舞台は朝の小さなカフェ。エプロンを着けたフクロウは
眠気で片目が半分閉じ、羽も少し乱れているが、ピッチャーを
持つ姿勢だけは一人前で、陶器のマグへミルクを注いでいる。
泡の上に現れたハートは見事に傾いていて、その傾きが
この絵の笑いの全てだ。真剣さと結果の落差が一目で読める
よう、構図はフクロウ・ピッチャー・マグの三点に絞った。
プログラムの仕事は画像を加工することではない。
PNG のヘッダーで 1024x1024 を確認し、entry.png を
そのまま /output/entry.png へ複写して、決定的瞬間を
一切劣化させずに届けることにある。
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def receipt_tag(image_path: Path) -> str:
    """Derive a small receipt tag from the picture's byte count.

    Folding the size into kilobytes plus a remainder gives
    every version of the sleepy barista its own label, so
    swapped or regenerated files are easy to spot in logs.
    """
    size = image_path.stat().st_size
    return f"owl-receipt:{size // 1024}kb+{size % 1024}b#{size % 89:02d}"


def baristas_excuse() -> str:
    """Give the owl's official excuse for the leaning heart.

    The defence is simple and impossible to refute: the
    pour was executed at reduced vision, voluntarily, in
    the service of cuteness, before the first coffee of
    the day had any chance to work.
    """
    return "Poured at half vision: one eye was still on its own coffee break."


def regulars_verdict() -> str:
    """Record how the first regular customer judged the result.

    A leaning heart that gets reordered stops being a flaw
    and becomes the house style, so the verdict matters:
    tomorrow's order is the same crooked heart, requested
    by name, with the lean specified in advance.
    """
    return "The regular reorders it tomorrow morning and asks for the lean by name."


def header_says_square_1024(image_path: Path) -> bool:
    """Read the PNG header and confirm the picture is 1024 by 1024.

    File names can lie and folders can be renamed, but the
    IHDR chunk states the true dimensions, so this helper
    trusts the header over every other piece of evidence.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def main() -> None:
    assert header_says_square_1024(SOURCE), "bounty gate: the picture must be 1024x1024"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{receipt_tag(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(baristas_excuse())
    print(regulars_verdict())


if __name__ == "__main__":
    main()
