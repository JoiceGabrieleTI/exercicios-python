print("=== CALCULADORA DE HORAS DE ESTUDO ===")
minutos_dia =int(input("Quantos minutos voce estuda por dia?"))
dias_semana = int(input("Quantos dias na semana voce estuda?"))
total_horas_mes = (minutos_dia * dias_semana * 4) / 60
print(f"Voce estuda um total de {total_horas_mes:.2f} horas por mes.")