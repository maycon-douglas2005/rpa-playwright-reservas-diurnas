import datetime

DIAS_SEMANA = {
    "Seg": 0,
    "Ter": 1,
    "Qua": 2,
    "Qui": 3,
    "Sex": 4,
}

def retorna_data_reserva(dia: str) -> str:


    dia_tratado = str(dia).strip()

    if dia_tratado not in DIAS_SEMANA:
        raise ValueError(f"Dia da semana inválido: {dia}")


    hoje = datetime.date.today()
    dias_ate_proxima_semana = 7 - hoje.weekday()
    proxima_segunda = hoje + datetime.timedelta(days=dias_ate_proxima_semana)

    data_reserva = proxima_segunda + datetime.timedelta(days=DIAS_SEMANA[dia_tratado])

    return data_reserva.strftime("%d/%m/%Y")