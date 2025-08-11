import pandas as pd

def processar_planilha(file, tipo, email):
    # Lê a planilha
    try:
        df_escala = pd.read_excel(file, sheet_name="Escala Operacional")
    except Exception as e:
        return pd.DataFrame([["Erro ao ler planilha", str(e)]], columns=["Erro", "Detalhes"])

    # Filtro por tipo de usuário
    if tipo.lower() == "gerente":
        return df_escala
    elif tipo.lower() == "coordenador":
        # Aqui filtramos apenas dados do coordenador - ajustar a coluna conforme sua planilha
        return df_escala[df_escala["COORDENADOR"].str.contains("Kiki", na=False)]
    else:
        # Analista - ajusta para filtrar pelo nome do analista
        return df_escala[df_escala["ANALISTA"].str.contains("Ana", na=False)]
