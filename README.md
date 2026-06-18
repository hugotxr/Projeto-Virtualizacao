# Projeto — Atualização Automática de Containers Com Tag Latest(Updater)
Equipe: Hugo Teixeira , Evandi Francisco , Jhonathan Gabriel

## Arquitetura da Solução
O projeto foi desenvolvido em Python utilizando uma arquitetura modular para separar responsabilidades e facilitar a manutenção:
* **Módulo `updater` (`core.py`):** Lida com a comunicação com a API do Docker. Responsável por buscar as imagens (`pull`), inspecionar containers e realizar o ciclo de recriação.
* **Módulo `scheduler` (`job.py`):** Gerencia o loop de execução e o intervalo de tempo entre as verificações.
* **`main.py`:** Ponto de entrada que inicializa a aplicação.
* **Docker Compose:** O próprio script roda dentro de um container isolado, com mapeamento do volume `/var/run/docker.sock`, permitindo que o sistema atue como gerenciador do host.

## Funcionamento da Detecção e Estratégias de Atualização
A automação utiliza a estratégia de **Docker pull periódico** combinado com a **Comparação de digest (IDs)** via API oficial.
1. O robô faz o pull da tag `latest` da imagem monitorada.
2. Compara o ID remoto gerado com o ID da imagem local.
3. Se houver divergência, o processo de atualização é acionado.
4. **Estratégia de Recriação com Estado:** O sistema lê os atributos do container antigo (variáveis de ambiente e mapeamento de portas) antes de pará-lo e removê-lo. O novo container é instanciado preservando essas configurações, sem uso de ferramentas de linha de comando (CLI), apenas via SDK nativo.

## Instruções de Execução
Pré-requisitos: Ter o ambiente Linux com Docker e o plugin **Docker Compose V2** instalados.

1. Clone o repositório em sua máquina.
2. Acesse a pasta raiz do projeto.
3. Suba o ambiente e construa a imagem do robô com o comando:
   `docker compose up -d --build`
4. Acompanhe as verificações em tempo real através dos logs:
   `docker logs -f sistema-updater`

## Limitações Conhecidas
* O projeto não implementa *Rolling Update* ou *Blue/Green Deployment*, havendo um breve período de inatividade (downtime) durante a remoção do container antigo e a criação do novo.
* Não há interface web/dashboard; todo o monitoramento e saída de dados é feito via logs do console.
* Falta de rollback automático caso a nova imagem suba com erros internos.

## Dificuldades Encontradas e Aprendizados Obtidos
* **Dificuldades:** 1. Lidar com pacotes legados no ambiente Linux. A versão antiga do `docker-compose` (v1) gerava falhas de leitura de atributos (`KeyError: 'ContainerConfig'`). Foi necessário migrar para o plugin oficial `docker compose` (V2).
  2. Entender o comportamento da API do Docker, percebendo que a recriação só deve ocorrer se a imagem remota efetivamente mudar, e não apenas se o container for removido manualmente.
3. manutençao e desenvolvimento do projeto , onde tivemos que fazer testes e varias modificaçaoes utilizando de ferramentas como IA , para conseguirmos desenvolver o projeto
* **Aprendizados:** 1. Compreensão prática de como orquestradores (como Watchtower) funcionam por trás dos panos, manipulando o socket `/var/run/docker.sock`.
  2. Estruturação de projetos em Python de forma modular (`__init__.py`, separação por diretórios).
  3. Formas de monitorar containers e a flexibilidade em subir um container quando outro cair
