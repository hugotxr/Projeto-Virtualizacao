import docker

client = docker.from_env()

def verificar_atualizacao(nome_imagem):
    try:
        imagem_local = client.images.get(nome_imagem)
        id_local = imagem_local.id
    except docker.errors.ImageNotFound:
        id_local = None

    try:
        # Baixa a imagem mais recente do registry
        imagem_remota = client.images.pull(nome_imagem)
        id_remoto = imagem_remota.id
        
        # Compara a imagem baixada com a local
        if id_local != id_remoto:
            # 2. Nova versão detectada (MENSAGEM EXATA DO PROFESSOR)
            print(f"Nova imagem detectada para {nome_imagem}")
            return True
        else:
            return False
            
    except Exception as e:
        return False

def atualizar_container(nome_imagem, nome_container):
    try:
        container_antigo = client.containers.get(nome_container)
        
        # Copia as configurações do antigo para não perder nada
        info = container_antigo.attrs
        variaveis_ambiente = info['Config'].get('Env', [])
        portas_antigas = info['HostConfig'].get('PortBindings', {})
        portas_novas = {}
        
        if portas_antigas:
            for porta_container, bindings in portas_antigas.items():
                if bindings:
                    portas_novas[porta_container] = bindings[0]['HostPort']
        
        # 3. Atualização automática (MENSAGENS EXATAS DO PROFESSOR)
        print("Parando container antigo")
        container_antigo.stop()
        
        print("Removendo container")
        container_antigo.remove()
        
    except docker.errors.NotFound:
        variaveis_ambiente = []
        portas_novas = {'80/tcp': 8080}

    print("Baixando nova imagem")
    client.images.pull(nome_imagem)

    print("Criando novo container")
    try:
        novo_container = client.containers.run(
            nome_imagem,
            name=nome_container,
            detach=True,
            environment=variaveis_ambiente,
            ports=portas_novas
        )
        print("Container atualizado com sucesso")
    except Exception as e:
        print(f"Erro ao criar o novo container: {e}")
