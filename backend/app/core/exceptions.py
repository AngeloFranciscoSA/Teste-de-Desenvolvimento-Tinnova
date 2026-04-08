class VehicleNotFoundError(Exception):
    def __init__(self, veiculo_id: int):
        self.veiculo_id = veiculo_id
        super().__init__(f"Veículo com id {veiculo_id} não encontrado")


class VehicleDuplicatePlateError(Exception):
    def __init__(self, placa: str):
        self.placa = placa
        super().__init__(f"Placa {placa} já cadastrada")


class CurrencyRateError(Exception):
    def __init__(self):
        super().__init__("Não foi possível obter a cotação do dólar")
