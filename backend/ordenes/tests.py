from django.test import TestCase

from .models import Orden
from .services import registrar_avance


class AvanceTests(TestCase):
    def setUp(self):
        self.orden = Orden.objects.create(
            folio="OP-TEST", producto="Tornillos", cantidad_planeada=100
        )

    def test_avance_valido(self):
        registrar_avance(self.orden.id, 30)
        registrar_avance(self.orden.id, 70)
        self.orden.refresh_from_db()
        self.assertEqual(self.orden.cantidad_producida, 100)
        self.assertEqual(self.orden.estado, "completada")

    def test_cantidad_invalida(self):
        with self.assertRaises(ValueError):
            registrar_avance(self.orden.id, 0)
        self.assertEqual(self.orden.avances.count(), 0)

    def test_exceso_de_produccion(self):
        with self.assertRaises(ValueError):
            registrar_avance(self.orden.id, 101)
        self.orden.refresh_from_db()
        self.assertEqual(self.orden.cantidad_producida, 0)