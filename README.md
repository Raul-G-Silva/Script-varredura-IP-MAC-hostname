# 📡 Network Scanner (Python + Scapy)

Ferramenta de reconhecimento de rede (Recon) desenvolvida para mapear dispositivos conectados na mesma sub-rede, identificando IP, MAC Address e Hostname.
Obs.: Antes usava o Advanced ip scanner, entretanto este se mostrava muito lento, visto que em ambientes corporativos atividades(geralmente críticas) necessitam de atitudes rápidas da equipe de suporte, criei este script que será incorporado a minha Toolbox, sinta-se se à vontade para usar em redes que você administra/gerencia.
## 🎯 Objetivo
Facilitar a identificação de dispositivos ativos na rede local sem depender de ferramentas externas pesadas (como Nmap) ou interfaces gráficas(Advanced Ip Scanner), ideal para diagnósticos rápidos via terminal.

## ⚙️ Pré-requisitos
* Python 3.x
* Permissões de Administrador/Root (necessário para criar pacotes ARP/Raw Sockets).
* Necessário conhecimento básico/intermediário de redes de computados

### Instalação das dependências

```bash
pip install scapy
# No Windows, pode ser necessário instalar o Npcap ([https://npcap.com/](https://npcap.com/))
🚀 Como Usar
Clone o repositório.

Abra um script com um editor de texto.

substitua a rede pelo endereçamento usado na sua rede (ex: 192.168.0.1/24).

Abra o terminal na pasta do script.

Execute o comando:

Bash

python scanner.py


📋 Exemplo de Saída
Plaintext

[*] Iniciando varredura na rede: 192.168.0.1/24...

============================================================
IP                   | MAC Address          | Hostname
============================================================
192.168.0.1          | AA:BB:CC:DD:EE:FF    | Router-Vivo
192.168.0.15         | 11:22:33:44:55:66    | Desktop-Raul
192.168.0.22         | 99:88:77:66:55:44    | Nome Desconhecido
============================================================
Total de dispositivos encontrados: 3
⚠️ Aviso Legal
Este script foi desenvolvido para fins educacionais e de administração de redes. Não utilize em redes onde você não tem autorização.

Autor: Raul Gomes

README gerado com auxílio do Gemini Pro. 🤖