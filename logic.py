class InventoryLogic:
    @staticmethod
    def validar_campos(nombre, precio, cantidad, stock_min):
        """Verifica que no haya campos vacíos y que los números sean válidos."""
        if not (nombre and precio and cantidad and stock_min):
            return False, "⚠️ Todos los campos son obligatorios."
        try:
            p = float(precio)
            c = int(cantidad)
            s = int(stock_min)
            if p < 0 or c < 0 or s < 0:
                return False, "⚠️ Los valores no pueden ser negativos."
            return True, ""
        except ValueError:
            return False, "⚠️ Precio debe ser número y cantidades deben ser enteros."

    @staticmethod
    def normalizar_nombre(nombre):
        """Pone mayúscula inicial a cada palabra (Ej: 'papa criolla' -> 'Papa Criolla')."""
        return nombre.strip().title()

    @staticmethod
    def formato_cop(valor):
        """Convierte números al formato de moneda colombiana."""
        return f"$ {int(valor):,}".replace(",", ".")