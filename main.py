# One short story, written to the output directory as entry.txt.
import os
from pathlib import Path

STORY = (
    "Di gang sempit belakang pasar, Miu, kucing oranye bertelinga sobek, "
    "mencuri bayangan. Ia menggigit bayangan tukang pos, anak bersepeda, dan "
    "nenek penjual jamu, lalu menyeretnya seperti selimut hitam ke kolong "
    "jembatan, tempat tiga anaknya menggigil di kardus basah.\n"
    "Warga mengira Miu nakal. Suatu malam hujan turun deras; air naik, kardus "
    "hanyut, dan anak-anak Miu mengeong dari atas ban bekas. Raka, anak yang "
    "bayangannya dicuri, datang membawa payung dan senter. Ia melihat "
    "bayangan-bayangan itu terbentang di atas anak kucing, menahan tetes "
    "hujan seperti atap.\n"
    "Raka meletakkan peti kayu kering di bawah jembatan. Miu menatapnya lama, "
    "lalu mengembalikan bayangan Raka, tetapi bentuknya kini seperti kucing "
    "kecil yang mengikutinya pulang.\n"
    "Sejak itu, setiap senja, bayangan Raka berlari mendahuluinya ke "
    "jembatan, membawa pulang cahaya terakhir untuk Miu dan anak-anaknya."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
