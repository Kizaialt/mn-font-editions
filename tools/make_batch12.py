"""Settings of the batch 12 editions (2026-12-23).

    python -P tools/make_batch12.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import CAPS_U_FROM_V, O_UNION, U_FROM_V, Y_FROM_V
from make_batch6 import bars, fam, fit, grid
from make_batch7 import comp
from make_batch8 import ROUND, own, parts

SWEEP = "D:/Claude/font-packs/sweep"


def gh(n, repo, file):
    """n: the search the file came from"""
    r = repo.replace("/", "__"); d = pathlib.Path(f"{SWEEP}{n}")
    return "https://github.com/" + repo, d / "gh" / r / file, d / "lic" / (r + ".txt")


V = {**U_FROM_V}
FAMS = {
    "noogamono": fam("Nooga Mono", "Nooga Mono MN", None, gh(8, "nooga/nooga-mono", "NoogaMono-Regular.ttf"), V, regular=True),
    "kubetmono": fam("Kubet Mono", "Kubet Mono MN", None, gh(8, "kubet/kubet-mono", "KubetMono-Regular.ttf"), V, regular=True),
    "photonicocode": fam("Photonico Code", "Photonico Code MN", None, gh(8, "Photonico/Photonico_Code", "Photonico-Regular.ttf"), V, regular=True),
    "garamontocode": fam("Garamonto Code", "Garamonto Code MN", None, gh(8, "rizese/garamonto-code", "GaramontoCode.ttf"), V, regular=True),
    "funeversans": fam("Funever Sans Display", "Funever Sans Display MN", None, gh(8, "AlloyDome/Funever-Sans", "FuneverSansDisplay-Regular.ttf"), V, regular=True),
    "k8x12": fam("k8x12+", "k8x12plus MN", None, gh(8, "ItMarki/k8x12plus", "k8x12+.ttf"),
                 {"uni04E8": grid("@О", 100, 900, [".####."] + ["#....#"] * 3 + ["######"] + ["#....#"] * 3 + [".####."]),
                  "uni04E9": grid("@о", 100, 600, [".###.", "#...#", "#####", "#...#", "#...#", ".###."]),
                  "uni04AE": grid("@Т", 100, 900, ["#.....#"] * 2 + [".#...#."] * 2 + ["..#.#.."] * 2 + ["...#..."] * 3),
                  "uni04AF": grid("@у", 100, 600, ["#...#"] * 2 + [".#.#."] * 2 + ["..#.."] * 3),
                  "uni20AE": grid("@Т", 100, 900, ["#######", "...#...", "...#.##", "..###..", "##.#.##", "..###..", "##.#...", "...#...", "...#..."])}, regular=True),
    "pixelultima": fam("Pixel Ultima", "Pixel Ultima MN", None, gh(8, "DeeJayLSP/pixel-ultima-font", "pixel-ultima-regular.ttf"),
                       {"uni04E8": grid("@О", 4, 52, ["..###..", ".#...#."] + ["#.....#"] * 4 + ["#######"] + ["#.....#"] * 4 + [".#...#.", "..###.."]),
                        "uni04E9": grid("@о", 4, 40, ["..###..", ".#...#.", "#.....#", "#.....#", "#######", "#.....#", "#.....#", "#.....#", ".#...#.", "..###.."]),
                        "uni04AF": grid("@у", 4, 40, ["#.....#"] * 3 + [".#...#."] * 3 + ["..#.#.."] * 2 + ["...#..."] * 5),
                        "uni20AE": grid("@T", 4, 52, ["#######", "...#...", "...#...", "...#.##", "..###..", "##.#...", "...#.##", "..###..", "##.#..."] + ["...#..."] * 4)}, regular=True),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=12)
