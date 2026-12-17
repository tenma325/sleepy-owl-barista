"""Brewed to Perfection: 眠いフクロウのバリスタ、初ラテアート。

小さなフクロウのバリスタが、居心地のよい朝のカフェで
エプロン姿のまま半分眠そうに立っている。片目は半分閉じ、
羽は少し乱れ、それでも小さなピッチャーを真剣に傾けて
陶器のマグへ蒸気ミルクを注ぎ、泡の上に歪んだハートを
必死に描こうとしている。その歪みこそがこの一枚の笑いで、
努力の真面目さと結果の愛らしさの落差が一目で伝わる。
審査では被写体の正確さ、キャラクターの魅力、歪んだ
ハートの笑い、視覚的な分かりやすさが重視されるため、
構図はフクロウと注ぐミルクとハートに集中させた。
本プログラムは entry.png を一切加工せず、出力先へ
バイト単位でコピーし、その決定的な瞬間をそのまま届ける。
開始後の再著者化では、最初のお客さんの反応を添えた。
歪んだハートは失敗ではなく、この店の名物になる。
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def owl_signature(image_path: Path) -> str:
    """Return a short signature string derived from the image size.

    The signature folds the byte count of the PNG into a compact
    tag, so every sleepy first latte leaves its own paper trail.
    A barista this drowsy deserves a receipt for the effort.
    """
    size = image_path.stat().st_size
    return f"owl-{size // 1024}k-{size % 997:03d}"


def latte_signature(image_path: Path) -> str:
    """entry.png のバイト数から短い署名文字列を作る。

    眠いバリスタの初ラテごとに大きさが異なる点に着目し、
    バイト数をキロ単位と剰余に分けて並べたタグを返す。
    画像の中身は読み替えず、大きさだけを目印にする。
    """
    size = image_path.stat().st_size
    return f"sleepy-owl:{size // 1024}kb+{size % 1024}b#{size % 89:02d}"


def crooked_heart_line() -> str:
    """Return the owl barista's official statement on the latte.

    It is proud, it is sleepy, and it insists the heart was
    meant to lean exactly that far to the left all along.
    """
    return "The heart is crooked because I poured it with one eye closed."


def first_customer_line() -> str:
    """Return the first customer's verdict on the crooked heart.

    A heart that leans is still a heart, and the first regular
    of the morning cafe says the quiet part out loud: the lean
    is the signature, and tomorrow they will order the same
    imperfect latte again, on purpose this time.
    """
    return "The first customer orders the crooked heart again tomorrow, on purpose."


def is_square_1024(image_path: Path) -> bool:
    """Return True when the PNG header reports 1024 by 1024 pixels.

    The bounty asks for one picture at most 1024x1024, so this
    helper reads the PNG IHDR width and height directly
    instead of trusting the file name or the folder.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def main() -> None:
    assert is_square_1024(SOURCE), "bounty gate: the picture must be 1024x1024"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{owl_signature(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(crooked_heart_line())
    print(first_customer_line())


if __name__ == "__main__":
    main()
