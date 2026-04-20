# app/motor_descuento.py
# Lógica MIGRADA desde el monolito (mismo código, pero mejorado)

class MotorDescuentos:
    
    # Constantes para eliminar números mágicos
    VIP_DESCUENTO = 20
    ANTIGUEDAD_DESCUENTO = 10
    MAX_DESCUENTO = 25
    ANTIGUEDAD_MINIMA = 5

    def calcular(self, precio_base: float, tiene_codigo_vip: bool, antiguedad: int) -> float:
        """
        Calcula el precio final aplicando descuentos.
        
        Args:
            precio_base: Precio base del servicio
            tiene_codigo_vip: Si el usuario tiene código VIP
            antiguedad: Meses de antigüedad del usuario
        
        Returns:
            Precio final con descuentos aplicados (máximo 25%)
        """
        descuento = 0

        # Descuento por código VIP
        if tiene_codigo_vip:
            descuento += self.VIP_DESCUENTO

        # Descuento por antigüedad
        if antiguedad >= self.ANTIGUEDAD_MINIMA:
            descuento += self.ANTIGUEDAD_DESCUENTO

        # Limitar descuento máximo
        if descuento > self.MAX_DESCUENTO:
            descuento = self.MAX_DESCUENTO

        precio_final = precio_base * (1 - descuento / 100)
        return round(precio_final, 2)