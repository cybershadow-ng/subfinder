import socket, json, sys, subprocess, time
import dns.resolver


def dns_ipv4():
    try:

        dados = socket.getaddrinfo(dominio_montado, None, socket.AF_INET)
        addr = dados[2][4][0]
        print(f"\n🎯Dominio: {dominio_montado}")
        print(f"   IPV4: {addr}")

        return addr
    except socket.gaierror:
        return 0


def dns_ipv6():
    try:
        dados = socket.getaddrinfo(dominio_montado, None, socket.AF_INET6)
        addr = dados[2][4][0]
        print(f"   IPV6: {addr}")
        return addr
    except socket.gaierror:
        return 0


def dns_cname():
    while True:
        try:
            resposta = dns.resolver.resolve(dominio_montado, "CNAME")
            print(f"   CNAME: {resposta[0].target}")
            return str(resposta[0])
        except dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.NoNameservers:
            return 0
        except dns.resolver.LifetimeTimeout:
            time.sleep(2)

if len(sys.argv) < 2 or len(sys.argv) > 3:
    subprocess.run(["clear"])
    sys.exit("Uso: python3 main.py [DOMAIN] [WORDLIST]")
dominio = sys.argv[1]
if len(sys.argv) == 3:
    arquivo_wordlist = sys.argv[2]
else:
    arquivo_wordlist = "wordlist.txt"

consultado = []
dominios = {}
dominios4 = {}
dominios6 = {}
dominios_cname = {}


try:
    subprocess.run(["clear"])
    print("=" * 20)
    print(f"Domínio: {dominio}")
    print("=" * 20)
    with open(arquivo_wordlist) as wordlist:
        for i in wordlist.readlines():
            i = i.replace("\n", "")
            dominio_montado = f"{i}.{dominio}"
            if dominio_montado not in consultado:
                consultado.append(dominio_montado)
                addr4 = dns_ipv4()
                addr6 = dns_ipv6()
                cname = dns_cname()

                if addr4 != 0:
                    dominios4[dominio_montado] = [addr4]
                if addr6 != 0:
                    dominios6[dominio_montado] = [addr6]
                if cname != 0:
                    dominios_cname[dominio_montado] = cname
            else:
                None

    dominios["ipv4"] = dominios4
    dominios["ipv6"] = dominios6
    dominios["cname"] = dominios_cname
    dominios_json = json.dumps(dominios)

    with open(f"{dominio}-subdomains.json", "w") as f:
        f.write(dominios_json)
except KeyboardInterrupt:
    subprocess.run(["clear"])
