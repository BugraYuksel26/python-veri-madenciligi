"""Dağıtımdaki defterler ve günlük veri için hızlı kontroller."""
from pathlib import Path
import unittest

import nbformat
import pandas as pd

KOK = Path(__file__).resolve().parent


class Defterler(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.yollar = sorted((KOK / "defterler").glob("*.ipynb"))
        cls.df = pd.read_csv(KOK / "veri/day.csv", parse_dates=["dteday"])

    def test_sira(self):
        self.assertEqual(len(self.yollar), 18)
        self.assertEqual({int(p.name[:2]) for p in self.yollar}, set(range(1,14)))

    def test_takvim(self):
        beklenen = pd.date_range("2011-01-01", "2012-12-31")
        self.assertTrue(self.df.dteday.is_unique)
        self.assertTrue((self.df.dteday == beklenen).all())
        self.assertFalse(self.df.isna().any().any())

    def test_toplam(self):
        self.assertTrue((self.df.casual + self.df.registered == self.df.cnt).all())
        self.assertEqual(self.df.cnt.sum(), 3292679)
        self.assertEqual(self.df.loc[self.df.cnt.idxmin(),"dteday"], pd.Timestamp("2012-10-29"))

    def test_ciktilar(self):
        for yol in self.yollar:
            with self.subTest(defter=yol.name):
                d = nbformat.read(yol, as_version=4)
                nbformat.validate(d)
                kod = [c for c in d.cells if c.cell_type=="code"]
                self.assertEqual([c.execution_count for c in kod], list(range(1,len(kod)+1)))
                for c in kod:
                    compile(c.source, yol.name, "exec")
                    self.assertNotIn("error", [o.output_type for o in c.outputs])

    def test_okuma_sayfasi(self):
        sayfa = (KOK / "docs/index.html").read_text(encoding="utf-8")
        self.assertEqual(sayfa, (KOK / "defterler.html").read_text(encoding="utf-8"))
        for no in range(1, len(self.yollar) + 1):
            self.assertIn(f'id="d{no}"', sayfa)

    def test_baglantilar(self):
        metin = (KOK / "README.md").read_text(encoding="utf8")
        for yol in self.yollar:
            self.assertIn("defterler/"+yol.name, metin)


if __name__ == "__main__":
    unittest.main()
