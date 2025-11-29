import scapy.all as scapy
import socket

def obter_nome_host(ip):
    try:
        nome, _, _ = socket.gethostbyaddr(ip)
        return nome
    except socket.herror:
        return "Nome Desconhecido"
    except Exception:
        return "N/A"

def scan_rede(ip_alvo):
    print(f"\n[*] Iniciando varredura na rede: {ip_alvo}")
    print("[*] Aguarde... isso pode levar alguns segundos.\n")
    
    arp_request = scapy.ARP(pdst=ip_alvo)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    pacote_completo = broadcast / arp_request
    
    respondidos = scapy.srp(pacote_completo, timeout=2, verbose=False)[0]
    
    print("="*60)
    print(f"{'IP':<20} | {'MAC Address':<20} | {'Hostname'}")
    print("="*60)
    
    lista_dispositivos = []
    
    for elemento in respondidos:
        ip = elemento[1].psrc
        mac = elemento[1].hwsrc
        
        nome = obter_nome_host(ip)
        
        print(f"{ip:<20} | {mac:<20} | {nome}")
        
        dicionario_cliente = {"ip": ip, "mac": mac, "nome": nome}
        lista_dispositivos.append(dicionario_cliente)
        
    print("="*60)
    print(f"Total de dispositivos encontrados: {len(lista_dispositivos)}")

if __name__ == "__main__":
    faixa_ip = input("192.168.101.0/24")
    scan_rede(faixa_ip)