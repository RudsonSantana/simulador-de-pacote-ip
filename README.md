# simulador-de-pacote-IP
Projeto de simulador de pacotes IP, feito para a disciplina de Programação de Computadores do curso de Tecnologia em Redes de Computadores.
# Simulador de Redes de Computadores

Simulador de Redes de Computadores

Introdução

Projeto desenvolvido em Python com o objetivo de simular a comunicação entre dispositivos em uma rede de computadores.

O simulador permite enviar pacotes entre endereços IP, visualizar o caminho percorrido, identificar o próximo salto, controlar o TTL e simular mensagens ICMP em situações de erro, como ausência de rota e TTL excedido.

O projeto tem finalidade acadêmica e busca aplicar conceitos fundamentais de redes de computadores e programação.

Instruções de uso

1. Requisitos

Python instalado.

Arquivos do projeto organizados em suas respectivas pastas.

2. Clonar o repositório

git clone URL_DO_REPOSITORIO

3. Acessar a pasta

cd simulador-redes

4. Executar o programa

python main.py

5. Utilização

Informe os seguintes dados solicitados pelo programa:

IP de origem;

IP de destino;

Mensagem a ser enviada.

O simulador realizará a validação dos endereços e, se forem válidos, iniciará o encaminhamento do pacote, exibindo o percurso e o TTL atualizado.

Para encerrar, informe uma mensagem vazia.
