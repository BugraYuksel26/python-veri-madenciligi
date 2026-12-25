"""Defterleri ayrı çekirdeklerde çalıştırır. --kaydet çıktıları yerinde yeniler."""
import argparse
from pathlib import Path
import os

import nbformat
from nbclient import NotebookClient

DIZIN = Path(__file__).resolve().parent / "defterler"


def calistir(yol, kaydet=False):
    defter = nbformat.read(yol, as_version=4)
    nbformat.validate(defter)
    istemci = NotebookClient(defter, timeout=150, kernel_name="python3", record_timing=False,
                             resources={"metadata": {"path": str(yol.parent)}})
    istemci.execute()
    if kaydet:
        nbformat.write(defter, yol)
    print(f"Tamamlandı • {yol.stem}", flush=True)


if __name__ == "__main__":
    if os.name == "nt":
        import asyncio
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bolum", type=int, choices=range(1, 14))
    parser.add_argument("--kaydet", action="store_true")
    args = parser.parse_args()
    os.environ.setdefault("OMP_NUM_THREADS", "2")
    yollar = sorted(DIZIN.glob(f"{args.bolum:02d}*.ipynb" if args.bolum else "*.ipynb"))
    if not yollar:
        raise FileNotFoundError("Defter bulunamadı.")
    for dosya in yollar:
        calistir(dosya, args.kaydet)

