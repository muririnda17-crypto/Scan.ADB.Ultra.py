#!/usr/bin/env python3

# ==========================================================
#              SCANNER.MURILOSS ULTRA PRO
#          MOBILE DIAGNOSTIC & SECURITY REPORT
#
#                 TERMUX ANDROID EDITION
#
#                    PARTE 1/2
# ==========================================================


import os
import sys
import json
import time
import platform
import subprocess

from datetime import datetime



# ==========================================================
# CONFIGURAÇÕES
# ==========================================================


NOME_SCANNER = "SCANNER.MURILOSS ULTRA PRO"

VERSAO = "6.0 ADVANCED DIAGNOSTIC"



RELATORIO = {

    "scanner": NOME_SCANNER,

    "versao": VERSAO,

    "inicio": str(datetime.now()),

    "autorizacao": {},

    "modulos": {},

    "modo_avancado": {}

}



# ==========================================================
# CORES TERMINAL
# ==========================================================


RESET = "\033[0m"

VERDE = "\033[92m"

VERMELHO = "\033[91m"

AMARELO = "\033[93m"

AZUL = "\033[94m"

CIANO = "\033[96m"

BRANCO = "\033[97m"



# ==========================================================
# INTERFACE VISUAL
# ==========================================================


def limpar():

    os.system("clear")



def linha():

    print(

        AZUL +

        "=" * 70 +

        RESET

    )



def titulo(texto):

    linha()

    print(

        CIANO +

        texto.center(70)

        +

        RESET

    )

    linha()



def barra(texto):


    print()

    print(

        CIANO +

        texto +

        RESET

    )


    tamanho = 35


    for i in range(tamanho + 1):


        progresso = (

            "█" * i +

            "-" * (tamanho - i)

        )


        porcentagem = int(

            (i / tamanho) * 100

        )


        print(

            f"\r[{progresso}] {porcentagem}%",

            end=""

        )


        time.sleep(0.03)



    print()



# ==========================================================
# EXECUTOR SEGURO
# ==========================================================


def comando(cmd):

    try:

        resultado = subprocess.check_output(

            cmd,

            shell=True,

            stderr=subprocess.DEVNULL,

            text=True

        )


        if resultado.strip():

            return resultado.strip()


        return "Sem informação disponível"



    except:


        return "Sem acesso"



# ==========================================================
# STATUS DO SCANNER
# ==========================================================


def confirmado():

    return "✓ CONFIRMADO"



def nao_encontrado():

    return "✗ NÃO DETECTADO"



def limitado():

    return "⚠ NÃO CONFIRMADO"



# ==========================================================
# AUTORIZAÇÃO DO USUÁRIO
# ==========================================================


def autorizacao():


    titulo(

        "AUTORIZAÇÃO DO PROPRIETÁRIO"

    )


    print("""

Este scanner analisa somente informações
permitidas pelo próprio Android.

Módulos:

✓ Sistema
✓ Hardware
✓ Rede
✓ VPN e Proxy
✓ Aplicativos
✓ Armazenamento
✓ Diagnóstico avançado opcional


Deseja iniciar?

Digite SIM ou NÃO.

""")


    resposta = input(

        "Autorização: "

    )



    permitido = (

        resposta.lower()

        ==

        "sim"

    )



    RELATORIO["autorizacao"] = {


        "status":

        "AUTORIZADO"

        if permitido

        else

        "NEGADO",


        "data":

        str(datetime.now())

    }



    return permitido



# ==========================================================
# SALVAR DADOS
# ==========================================================


def salvar(nome, dados):

    RELATORIO["modulos"][nome] = dados



# ==========================================================
# BANNER INICIAL
# ==========================================================


def iniciar_tela():


    limpar()


    titulo(

        NOME_SCANNER

    )


    print(

        BRANCO +

        """

      ULTRA MOBILE DIAGNOSTIC SYSTEM

          PRECISION REPORT ENGINE

        """

        +

        RESET

    )


    print(

        "Versão:",

        VERSAO

    )


    print(

        "Data:",

        datetime.now()

    )


    linha()



# ==========================================================
# ANÁLISE DO SISTEMA
# ==========================================================


def sistema_scan():


    barra(

        "Analisando sistema Android..."

    )


    dados = {


        "Fabricante":

        comando(

            "getprop ro.product.manufacturer"

        ),



        "Modelo":

        comando(

            "getprop ro.product.model"

        ),



        "Android":

        comando(

            "getprop ro.build.version.release"

        ),



        "API":

        comando(

            "getprop ro.build.version.sdk"

        ),



        "Arquitetura":

        platform.machine(),



        "Kernel":

        comando(

            "uname -a"

        )

    }



    salvar(

        "Sistema",

        dados

    )


    print(

        VERDE +

        "✓ Sistema concluído"

        +

        RESET

    )



# ==========================================================
# ANÁLISE DE HARDWARE
# ==========================================================


def hardware_scan():


    barra(

        "Analisando hardware..."

    )


    dados = {


        "CPU":

        comando(

            "cat /proc/cpuinfo | head -40"

        ),



        "Memória RAM":

        comando(

            "cat /proc/meminfo | head -30"

        ),



        "Tempo ligado":

        comando(

            "uptime"

        )

    }



    salvar(

        "Hardware",

        dados

    )


    print(

        VERDE +

        "✓ Hardware concluído"

        +

        RESET

    )



# ==========================================================
# CONTINUA NA PARTE 2/2
# ==========================================================
# ==========================================================
#              SCANNER.MURILOSS ULTRA PRO
#          MOBILE DIAGNOSTIC & SECURITY REPORT
#
#                    PARTE 2/2
# ==========================================================



# ==========================================================
# ANÁLISE DE ARMAZENAMENTO
# ==========================================================


def armazenamento_scan():


    barra(

        "Analisando armazenamento..."

    )


    dados = {


        "Espaço em disco":

        comando(

            "df -h"

        ),



        "Arquivos públicos":

        comando(

            "ls -la ~/storage/shared 2>/dev/null"

        ),



        "Diretório":

        comando(

            "pwd"

        )

    }



    salvar(

        "Armazenamento",

        dados

    )



    print(

        VERDE +

        "✓ Armazenamento concluído"

        +

        RESET

    )



# ==========================================================
# ANÁLISE DE REDE
# ==========================================================


def rede_scan():


    barra(

        "Analisando rede..."

    )


    dados = {


        "Interfaces":

        comando(

            "ip addr"

        ),



        "Rotas":

        comando(

            "ip route"

        ),



        "DNS":

        comando(

            "getprop | grep dns"

        ),



        "Teste conexão":

        comando(

            "ping -c 1 8.8.8.8"

        )

    }



    salvar(

        "Rede",

        dados

    )



    print(

        VERDE +

        "✓ Rede concluída"

        +

        RESET

    )



# ==========================================================
# VPN E PROXY
# ==========================================================


def vpn_proxy_scan():


    barra(

        "Verificando VPN e Proxy..."

    )



    interfaces = comando(

        "ip addr"

    )


    proxy = comando(

        "getprop | grep proxy"

    )



    evidencias = []



    if "tun" in interfaces.lower():

        evidencias.append(

            "Interface TUN encontrada"

        )



    if "vpn" in interfaces.lower():

        evidencias.append(

            "Referência VPN encontrada"

        )



    if evidencias:


        vpn_status = confirmado()


    else:


        vpn_status = limitado()



    if proxy != "Sem acesso" and proxy.strip():


        proxy_status = confirmado()


    else:


        proxy_status = nao_encontrado()



    dados = {


        "VPN": {


            "Resultado":

            vpn_status,


            "Evidências":

            evidencias

        },



        "Proxy": {


            "Resultado":

            proxy_status,


            "Configuração":

            proxy

        }

    }



    salvar(

        "VPN_PROXY",

        dados

    )



# ==========================================================
# APLICATIVOS
# ==========================================================


def aplicativos_scan():


    barra(

        "Analisando aplicativos..."

    )


    dados = {


        "Pacotes instalados":

        comando(

            "pm list packages"

        ),



        "Observação":

        "O scanner mostra informações acessíveis pelo Android."

    }



    salvar(

        "Aplicativos",

        dados

    )



# ==========================================================
# MODO AVANÇADO ADB WI-FI
# ==========================================================


def modo_adb_wifi():


    titulo(

        "MODO AVANÇADO ADB WI-FI"

    )


    print("""

Este modo precisa ser autorizado
pelo proprietário do aparelho.

Requisitos:

✓ Depuração sem fio ativada
✓ Código de pareamento do Android
✓ Usuário aceitando a conexão


""")



    escolha = input(

        "Ativar modo avançado? SIM/NÃO: "

    )



    if escolha.lower() == "sim":



        ip = input(

            "IP do dispositivo: "

        )



        porta = input(

            "Porta ADB: "

        )



        codigo = input(

            "Código de pareamento: "

        )



        RELATORIO["modo_avancado"] = {


            "status":

            "SOLICITADO",


            "IP informado":

            ip,


            "Porta":

            porta,


            "Pareamento":

            "INFORMADO PELO USUÁRIO"

        }



    else:


        RELATORIO["modo_avancado"] = {


            "status":

            "NÃO UTILIZADO"

        }



# ==========================================================
# RELATÓRIO FINAL
# ==========================================================


def relatorio_final():


    linha()


    print(

        CIANO +

        "RELATÓRIO COMPLETO"

        +

        RESET

    )


    linha()



    for modulo, dados in RELATORIO["modulos"].items():


        print()

        print(

            AZUL +

            "MÓDULO:",

            modulo,

            RESET

        )


        print(

            dados

        )


    linha()


    print(

        VERDE +

        "✓ SCAN FINALIZADO"

        +

        RESET

    )



# ==========================================================
# EXECUÇÃO
# ==========================================================


def main():


    iniciar_tela()



    if autorizacao():


        sistema_scan()


        hardware_scan()


        armazenamento_scan()


        rede_scan()


        vpn_proxy_scan()


        aplicativos_scan()


        modo_adb_wifi()


        relatorio_final()



    else:


        print(

            AMARELO +

            "Operação cancelada."

            +

            RESET

        )



if __name__ == "__main__":

    main()



# ==========================================================
# FIM SCANNER.MURILOSS ULTRA PRO
# ==========================================================