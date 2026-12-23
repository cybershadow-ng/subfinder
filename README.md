<div align="center">

# 🔎 Subfinder

**Descubra subdomínios a partir de uma wordlist, direto pelo terminal.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/interface-CLI-black)

[Instalação](#-instalação) • [Uso](#-uso) • [Como funciona](#-como-funciona) • [Roadmap](#-roadmap)

</div>

> [!WARNING]
> Use apenas em domínios seus ou com autorização explícita para testar.

## ✨ Funcionalidades

- 🌐 Resolução de IPv4 e IPv6
- 🔗 Consulta de registros CNAME
- 📄 Exportação em JSON
- 💾 Resultados parciais salvos com `Ctrl+C`

## 📦 Instalação

🐧 **Testado apenas no Linux.**

```bash
git clone https://github.com/cybershadow-ng/subfinder.git
cd subfinder
python3 -m venv .venv
source .venv/bin/activate
pip3 install dnspython
```

## 🚀 Uso

```bash
python3 subfinder.py DOMINIO [WORDLIST]
```

| Cenário | Comando | Entradas |
|---|---|---|
| Rápido (padrão) | `python3 subfinder.py exemplo.com` | 5.000 |
| Completo | `python3 subfinder.py exemplo.com wordlist-20k.txt` | 20.001 |
| Lista própria | `python3 subfinder.py exemplo.com minha_lista.txt` | a sua |

Exemplo de execução (valores ilustrativos):

```text
🔎 Testando: www.exemplo.com
   IPV4: 192.0.2.10
   IPV6: 2001:db8::10
```

## ⚙️ Como funciona

1. Lê a wordlist e monta cada candidato no formato `palavra.dominio`.
2. Consulta os endereços IPv4 e IPv6 pelo resolvedor do sistema.
3. Busca o registro CNAME com o `dnspython`.
4. Salva o que encontrou em `<dominio>-subdomains.json`:

```json
{
    "ipv4": { "www.exemplo.com": "192.0.2.10" },
    "ipv6": { "www.exemplo.com": "2001:db8::10" },
    "cname": { "blog.exemplo.com": "hospedagem.exemplo.net." }
}
```

## ⚠️ Limitações

- Consultas sequenciais: listas grandes demoram.
- Apenas o primeiro endereço IPv4 e IPv6 é registrado.
- Domínios com DNS wildcard podem gerar falsos positivos.

## 🗺 Roadmap

- [ ] Consultas em paralelo
- [ ] Detecção de wildcard
- [ ] Opções de linha de comando com `argparse`

## 🤝 Contribuindo

Sugestões e correções são bem-vindas. Abra uma *issue* descrevendo a ideia ou o problema, ou envie um *pull request*.

## 👨‍💻 Autor

Desenvolvido por **Aiyran Libanori**.
