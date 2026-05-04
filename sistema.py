from colorama import Fore, Style, init

# Prepara o terminal para mostrar as cores corretamente
init()

def mostrar_nivel_agua(nivel):
    # Lista com os avisos de cada nível
    avisos = [
        "Muito baixo (crítico)", # Nível 1
        "Baixo",                # Nível 2
        "Médio",                # Nível 3
        "Alto",                 # Nível 4
        "Muito alto (alerta)"   # Nível 5
    ]
    
    # Pega o texto da lista conforme o número do nível
    texto_aviso = avisos[nivel - 1]
    
    # Escolha da cor para cada situação
    if nivel == 1:
        cor_texto = Fore.RED
    elif nivel == 2:
        cor_texto = Fore.YELLOW
    elif nivel == 3:
        cor_texto = Fore.GREEN
    elif nivel == 4:
        cor_texto = Fore.CYAN
    elif nivel == 5:
        cor_texto = Fore.BLUE
    else:
        cor_texto = Fore.WHITE

    # Mostra a mensagem colorida e depois volta ao normal
    print(f"Nível {nivel}: {cor_texto}{texto_aviso}{Style.RESET_ALL}")

# --- Início da Simulação ---

print("--- CONTROLE DOS NÍVEIS DE ÁGUA ---")

# Testa cada nível, do 1 ao 5
for i in range(1, 6):
    mostrar_nivel_agua(i)

print("-----------------------------------")