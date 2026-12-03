
import urllib.request
import urllib.error
import json


# ==========================================
# FUNÇÃO CENTRAL DE REQUISIÇÃO HTTP
# ==========================================

def requisicao_api(url):
    resposta = None

    try:
        requisicao = urllib.request.Request(
            url,
            headers={"User-Agent": "TechFlowCore/1.0"}
        )

        resposta = urllib.request.urlopen(
            requisicao,
            timeout=10
        )

        dados = json.loads(
            resposta.read().decode("utf-8")
        )

        if not isinstance(dados, dict):
            raise ValueError("Resposta JSON em formato inesperado.")

        return {
            "sucesso": True,
            "dados": dados
        }

    except urllib.error.HTTPError as erro:
        return {
            "sucesso": False,
            "mensagem": f"Erro HTTP {erro.code}: serviço indisponível."
        }

    except urllib.error.URLError:
        return {
            "sucesso": False,
            "mensagem": "Sem conexão com a internet ou servidor indisponível."
        }

    except (TimeoutError, OSError):
        return {
            "sucesso": False,
            "mensagem": "Tempo de conexão esgotado."
        }

    except (json.JSONDecodeError, UnicodeDecodeError):
        return {
            "sucesso": False,
            "mensagem": "A API retornou dados inválidos."

        }

    except (ValueError, TypeError):
        return {
            "sucesso": False,
            "mensagem": "Formato de resposta inesperado."
        }

    except Exception:
        return {
            "sucesso": False,
            "mensagem": "Ocorreu um erro inesperado na consulta."
        }

    finally:
        if resposta is not None:
            resposta.close()


# ==========================================
# CONSULTA DE CEP - VIACEP
# ==========================================

def consultar_cep(cep):

    try:
        if not isinstance(cep, (str, int)) or isinstance(cep, bool):
            return {
                "sucesso": False,
                "mensagem": "Informe um CEP válido."
            }

        cep = str(cep).strip().replace("-", "").replace(".", "")

        if not cep.isdigit() or len(cep) != 8:
            return {
                "sucesso": False,
                "mensagem": "CEP inválido. Digite os 8 números."
            }

        url = f"https://viacep.com.br/ws/{cep}/json/"

        resultado = requisicao_api(url)

        if not resultado["sucesso"]:
            return resultado

        dados = resultado["dados"]

        if dados.get("erro"):
            return {
                "sucesso": False,
                "mensagem": "CEP não encontrado."
            }

        campos_obrigatorios = ["cep", "localidade", "uf"]

        if not all(dados.get(campo) for campo in campos_obrigatorios):
            return {
                "sucesso": False,
                "mensagem": "A API retornou um endereço incompleto."
            }

        return {
            "sucesso": True,
            "dados": dados
        }

    except Exception:
        return {
            "sucesso": False,
            "mensagem": "Não foi possível processar o CEP."
        }

    finally:
        print("Consulta de CEP finalizada.")


# ==========================================
# CONSULTA DO DÓLAR - AWESOMEAPI
# ==========================================

def consultar_cotacao_dolar():

    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

        resultado = requisicao_api(url)

        if not resultado["sucesso"]:
            return resultado

        cotacao = resultado["dados"].get("USDBRL")

        if not isinstance(cotacao, dict):
            return {
                "sucesso": False,
                "mensagem": "Cotação não encontrada."
            }

        valor = cotacao.get("bid")

        try:
            valor = float(valor)

            if valor <= 0:
                raise ValueError()

        except (ValueError, TypeError):
            return {
                "sucesso": False,
                "mensagem": "Valor da cotação inválido."
            }

        return {
            "sucesso": True,
            "dados": {
                "moeda": cotacao.get("name", "USD/BRL"),
                "valor": valor,
                "maxima": cotacao.get("high"),
                "minima": cotacao.get("low"),
                "data_hora": cotacao.get("create_date")
            }
        }

    except Exception:
        return {
            "sucesso": False,
            "mensagem": "Não foi possível consultar o dólar."
        }

    finally:
        print("Consulta de cotação finalizada.")


# ==========================================
# MENU PRINCIPAL
# ==========================================

def executar():

    while True:
        try:
            print("\n===== TECHFLOW CORE =====")
            print("1 - Consultar CEP")
            print("2 - Consultar cotação do dólar")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                cep = input("Digite o CEP: ").strip()

                resultado = consultar_cep(cep)

                if resultado["sucesso"]:
                    print("\nENDEREÇO ENCONTRADO:")
                    print(json.dumps(
                        resultado["dados"],
                        indent=4,
                        ensure_ascii=False
                    ))
                else:
                    print("\nERRO:", resultado["mensagem"])

            elif opcao == "2":
                resultado = consultar_cotacao_dolar()

                if resultado["sucesso"]:
                    print("\nCOTAÇÃO DO DÓLAR:")
                    print(json.dumps(
                        resultado["dados"],
                        indent=4,
                        ensure_ascii=False
                    ))
                else:
                    print("\nERRO:", resultado["mensagem"])

            elif opcao == "0":
                print("Encerrando o TechFlow Core...")
                break

            else:
                print("Opção inválida. Digite 1, 2 ou 0.")

        except (ValueError, TypeError):
            print("Entrada inválida. Tente novamente.")

        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")
            break

        except EOFError:
            print("\nEntrada encerrada. Finalizando programa.")
            break

        except Exception:
            print("Erro inesperado. O sistema continuará disponível.")

        finally:
            pass


if __name__ == "__main__":
    executar()
