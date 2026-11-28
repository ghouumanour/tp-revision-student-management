import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "http://127.0.0.1:5000"


class TestSelenium(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.wait = WebDriverWait(cls.driver, 10)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def calculer(self, notes, attendu):
        """Saisit les notes, clique, puis attend l'élément 'attendu'."""
        self.driver.get(URL)
        champ = self.driver.find_element(By.ID, "notes")
        champ.clear()
        champ.send_keys(notes)
        self.driver.find_element(By.ID, "calculer").click()
        resultat = self.wait.until(
            EC.visibility_of_element_located((By.ID, attendu))
        ).text
        return resultat

    def test_1_average_15(self):
        self.assertEqual(float(self.calculer("12,15,18", "moyenne")), 15)

    def test_2_average_10(self):
        self.assertEqual(float(self.calculer("10,10,10", "moyenne")), 10)

    def test_3_mention_echec(self):
        self.assertEqual(self.calculer("8,8,8", "mention"), "Échec")

    def test_4_mention_excellent(self):
        self.assertEqual(self.calculer("18,18,18", "mention"), "Excellent")

    def test_5_invalid_grade(self):
        self.assertIn("Erreur", self.calculer("12,25,18", "erreur"))

    def test_6_empty(self):
        self.assertIn("Erreur", self.calculer("", "erreur"))


if __name__ == "__main__":
    unittest.main()