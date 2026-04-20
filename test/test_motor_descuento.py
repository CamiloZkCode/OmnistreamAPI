# tests/test_motor_descuento.py
import unittest
import sys
import os

# Agregar la ruta del proyecto para poder importar
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.motor_descuento import MotorDescuentos


class MotorDescuentosTest(unittest.TestCase):

    def setUp(self):
        self.motor = MotorDescuentos()

    def test_regla_base(self):
        """Sin descuentos: precio_base = 100"""
        precio = self.motor.calcular(100, False, 0)
        self.assertEqual(precio, 100)

    def test_regla_codigo_vip(self):
        """Solo VIP: 20% de descuento -> 80"""
        precio = self.motor.calcular(100, True, 0)
        self.assertEqual(precio, 80)

    def test_regla_antiguedad(self):
        """Solo antigüedad (5+ meses): 10% de descuento -> 90"""
        precio = self.motor.calcular(100, False, 5)
        self.assertEqual(precio, 90)

    def test_regla_ambos_sin_limite(self):
        """VIP + antigüedad (20+10=30%): limitado a 25% -> 75"""
        precio = self.motor.calcular(100, True, 10)
        self.assertEqual(precio, 75)

    def test_regla_solo_vip_con_antiguedad_baja(self):
        """VIP + antigüedad baja (20+0=20%): 20% -> 80"""
        precio = self.motor.calcular(100, True, 2)
        self.assertEqual(precio, 80)

    def test_precio_base_diferente(self):
        """Precio base 200, VIP + antigüedad (limitado 25%) -> 150"""
        precio = self.motor.calcular(200, True, 10)
        self.assertEqual(precio, 150)

    def test_antiguedad_exacta_5(self):
        """Antigüedad exactamente 5 meses: aplica 10%"""
        precio = self.motor.calcular(100, False, 5)
        self.assertEqual(precio, 90)


if __name__ == "__main__":
    unittest.main()