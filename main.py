# Importa o agendador que está dentro da pasta scheduler
from scheduler.job import iniciar_monitoramento

if __name__ == "__main__":
    # Configurações iniciais
    imagem = "nginx:latest"
    nome_container = "app"
    
    # Dá o start no robô
    iniciar_monitoramento(imagem, nome_container, 30)
