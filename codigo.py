import pyautogui
from time import sleep

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1: Entrar no sistema da empresa

pyautogui.press("win")
pyautogui.write("Microsoft Edge")
pyautogui.press("enter")

# fazer uma pausa maior

sleep(3)

pyautogui.write(link)
pyautogui.press("enter")

sleep(3)

# Passo 2: Fazer Login
# Clicar no campo de email

pyautogui.press("tab")
pyautogui.write("login")
pyautogui.press("tab")
pyautogui.write("senha")
pyautogui.press("tab")
pyautogui.press("enter")

# Pausa pro site carregar

sleep(3)

# Passo 3: Abrir a base de dados

import pandas as pd

tabela = pd.read_csv(r"F:\Py\HashTag\produtos.csv")

for linha in tabela.index:

# Passo 4: Cadastrar 1 produto
# codigo
    pyautogui.click(x=691, y=246) # cod produto
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab") # marca produto
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab") # tipo do produto
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab") # categoria do produto
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab") # preço unitário do produto
    preço = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preço)
    pyautogui.press("tab") # custo do produto
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab") # OBS
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
# enviar
    pyautogui.press("tab")
    pyautogui.press("enter")
 