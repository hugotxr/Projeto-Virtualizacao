import time
# Importa as funções que foram criadas na outra pasta!
from updater.core import verificar_atualizacao, atualizar_container

def iniciar_monitoramento(nome_imagem, nome_container, intervalo_segundos):
    print(f"🕒 Iniciando monitoramento contínuo a cada {intervalo_segundos} segundos...")
    print("-" * 50)
    
    while True:
        teve_atualizacao = verificar_atualizacao(nome_imagem)
        
        if teve_atualizacao:
            atualizar_container(nome_imagem, nome_container)
        
        print(f"\n⏳ Aguardando {intervalo_segundos} segundos para a próxima checagem...\n")
        time.sleep(intervalo_segundos)
