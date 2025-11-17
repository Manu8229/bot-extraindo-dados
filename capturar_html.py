from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Caminho para o ChromeDriver, se necessário
driver = webdriver.Chrome()  # ou webdriver.Chrome(executable_path='CAMINHO_PARA_CHROMEDRIVER')

# Acesse a página da agenda
driver.get("https://www3.tjrj.jus.br/agendaweb/#/sessoesJulgamento/2grau")

# Aguarde o carregamento da tabela (ajuste o seletor conforme necessário)
wait = WebDriverWait(driver, 20)
tabela = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.fc-scrollgrid.fc-scrollgrid-liquid")))

# Capture o HTML da tabela
html_tabela = tabela.get_attribute('outerHTML')

# Salve em um arquivo para análise posterior
with open("agenda_tabela.html", "w", encoding="utf-8") as f:
    f.write(html_tabela)

driver.quit()