def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    grupo = texto.strip()

    if grupo == "":
        return ("Campo vazio")
    try:
      grupointeiro = int(grupo)
    except ValueError:
      return None, ("Número não é inteiro")

    if grupointeiro <1 or grupointeiro >8:
       return None, ("O intervalo deve ser entre 1 e 8")

    return grupointeiro, None

def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""

    dic = []
    for nums in oficinas:
       if nums["aberta"]:
          if nums["vagas"] >= tamanho:
            dic.append(nums)  

    return dic      
    # 2. Substitua o pass pela sua consulta.
    



# 4. Explique uma decisão. Complete os comentários abaixo.

# Trecho que decide a inclusão:

###  if nums["aberta"]:
###          if nums["vagas"] <= tamanho:
###            dic.append(nums) 


# Robótica e Cinema para um grupo de 4 pessoas:

### Robótica entra porque aberta está True, enquanto aberta em Cinema está False



# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):

### reduziriamos o número de vagas em 1 para fazer a verificação caso sobrasse, apareceria cordel e robotica
