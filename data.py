from openpyxl import load_workbook
from dotenv import load_dotenv
from pathlib import Path
import os
from datetime import datetime, timedelta

def retornaReservas():

    load_dotenv()

    caminho_arquivo = Path(os.getenv("EXCEL_PATH"))

    if not caminho_arquivo.exists():
        raise FileNotFoundError("Planilha Não Encontrada!")

    arquivo = load_workbook(caminho_arquivo, data_only=True)
    planilha = arquivo["Planilha1"]
    lista_reservas = []
    
    for (
        professor,
        dia,
        horario,
        semana_1,
        semana_2,
        semana_3,
        semana_4,
        agendamento,
    ) in planilha.iter_rows(min_row=2, min_col=5, max_col=12, values_only=True):
        if professor != "LIVRE" and professor is not None:
            horario_inicio, horario_final = horario.split(" à ")


            horario_final = datetime.strptime(horario_final, "%H:%M") - timedelta(minutes=5) 

            horario_final = horario_final.strftime("%H:%M")

            lista_reservas.append(
                {
                    "professor": str(professor),
                    "dia": str(dia),
                    "horario_inicial": str(horario_inicio),
                    "horario_final": str(horario_final),
                    "semana_1": str(semana_1),
                    "semana_2": str(semana_2),
                    "semana_3": str(semana_3),
                    "semana_4": str(semana_4),
                    "agendamento": str(agendamento),
                }
            )
            

    return lista_reservas
