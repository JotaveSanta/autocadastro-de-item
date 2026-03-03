import pyautogui
pyautogui.PAUSE = 1
link = ('https://dlp.hashtagtreinamentos.com/python/intensivao/login')

#Entrada no sistema com login
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
pyautogui.write(link)
pyautogui.press('enter')
pyautogui.click(x=667, y=487)
pyautogui.write('joaovitordevsupremo@gmail.com')
pyautogui.press('tab')
pyautogui.write('senhaforte123')
pyautogui.press('tab')
pyautogui.press('enter')

#Cadastro do produto
import pandas

tabela = pandas.read_csv('produtos.csv')

pyautogui.PAUSE = 0.3
print(tabela)
for linha in tabela.index:
    pyautogui.click(x=759, y=334)
    #codigo
    codigo = (tabela.loc[linha, 'codigo'])
    pyautogui.write(codigo)
    pyautogui.press('tab')
    #marca
    marca = (tabela.loc[linha,'marca'])
    pyautogui.write(marca)
    pyautogui.press('tab')
    #tipo
    tipo = (tabela.loc[linha, 'tipo'])
    pyautogui.write(tipo)
    pyautogui.press('tab')
    #categoria
    categoria = str(tabela.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')
    #precouni
    preco_unitario = str(tabela.loc[linha, 'preco_unitario'])
    pyautogui.write(preco_unitario)
    pyautogui.press('tab')
    #custo
    custo = str(tabela.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')
    #obs
    obs = str(tabela.loc[linha, 'obs'])
    pyautogui.write(obs)
    pyautogui.press('tab')
    pyautogui.press('enter')
    pyautogui.scroll(5000)
