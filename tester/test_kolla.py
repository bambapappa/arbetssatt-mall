"""Proven för verktyg/kolla.py. Varje regel har ett fall som ska fällas."""
import sys
import tempfile
import unittest
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / "verktyg"))
import kolla  # noqa: E402


class Kolla(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.rot = Path(self._tmp.name)
        self.skriv("AGENTS.md", "# Så arbetar vi\n")
        self.skriv("PROJEKT.md", "| **Alfa** | [`läge`](projekt/alfa/HANDOFF.md) |\n")
        self.skriv("projekt/alfa/HANDOFF.md", "# Alfa\n\n## Läget nu\n\nKlart.\n")

    def skriv(self, namn, text):
        p = self.rot / namn
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def fel(self):
        return "\n".join(kolla.kolla(self.rot))

    def test_ett_friskt_repo_gar_igenom(self):
        self.assertEqual(self.fel(), "")

    def test_tomt_underlag_falls(self):
        with tempfile.TemporaryDirectory() as d:
            fel = "\n".join(kolla.kolla(Path(d)))
        self.assertIn("AGENTS.md: saknas", fel)
        self.assertIn("PROJEKT.md: saknas", fel)
        self.assertIn("inga lägesfiler", fel)

    def test_for_lang_regelfil_falls(self):
        self.skriv("AGENTS.md", "rad\n" * (kolla.REGEL_RADER + 1))
        self.assertIn("AGENTS.md", self.fel())

    def test_lagesfil_pa_taket_gar_igenom_men_inte_over(self):
        self.skriv("projekt/alfa/HANDOFF.md", "r\n" * kolla.LAGE_RADER)
        self.assertEqual(self.fel(), "")
        self.skriv("projekt/alfa/HANDOFF.md", "r\n" * (kolla.LAGE_RADER + 1))
        self.assertIn("projekt/alfa/HANDOFF.md", self.fel())

    def test_fa_men_enorma_rader_falls(self):
        self.skriv("projekt/alfa/HANDOFF.md", "å" * kolla.LAGE_BYTE)
        self.assertIn("byte", self.fel())

    def test_projekt_utanfor_listan_falls(self):
        self.skriv("projekt/beta/HANDOFF.md", "# Beta\n")
        self.assertIn("projekt/beta", self.fel())

    def test_namnprefix_raknas_inte_som_traff(self):
        self.skriv("projekt/alf/HANDOFF.md", "# Alf\n")
        self.assertIn("projekt/alf:", self.fel())

    def test_mallen_behover_inte_sta_i_listan(self):
        self.skriv("projekt/_mall/HANDOFF.md", "# Mall\n")
        self.assertEqual(self.fel(), "")

    def test_trasig_lank_falls_men_inte_i_kodblock(self):
        self.skriv("README.md", "```\n[x](finns-inte.md)\n```\n")
        self.assertEqual(self.fel(), "")
        self.skriv("README.md", "[x](finns-inte.md#del)\n")
        self.assertIn("finns-inte.md", self.fel())

    def test_hemlighet_falls_utan_att_skrivas_ut(self):
        nyckel = "ghp_" + "a1B2" * 9
        self.skriv("projekt/alfa/BESLUT.md", f"token: {nyckel}\n")
        fel = self.fel()
        self.assertIn("projekt/alfa/BESLUT.md", fel)
        self.assertNotIn(nyckel, fel)

    def test_ord_som_slutar_pa_sk_ar_ingen_nyckel(self):
        self.skriv("projekt/alfa/BESLUT.md", "granskad Risk-main" + "a1" * 20 + "\n")
        self.assertEqual(self.fel(), "")
        self.skriv("projekt/alfa/BESLUT.md", "nyckel sk-" + "a1" * 20 + "\n")
        self.assertIn("hemlighet", self.fel())

    def test_for_manga_lardomar_falls(self):
        self.skriv("LARDOMAR.md", "".join(f"{n}. Regel\n" for n in range(1, kolla.LARDOMAR_ANTAL + 1)))
        self.assertEqual(self.fel(), "")
        self.skriv("LARDOMAR.md", "".join(f"{n}. Regel\n" for n in range(1, kolla.LARDOMAR_ANTAL + 2)))
        self.assertIn("LARDOMAR.md", self.fel())

    def test_det_riktiga_repot_gar_igenom(self):
        self.assertEqual(kolla.kolla(ROT), [])


if __name__ == "__main__":
    unittest.main()
