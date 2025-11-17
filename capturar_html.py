import argparse
import logging
import sys
from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

try:
    # Fornece suporte a instalação automática do ChromeDriver quando necessário
    # (requer webdriver-manager no requirements.txt)
    from webdriver_manager.chrome import ChromeDriverManager
    USE_WEBDRIVER_MANAGER = True
except Exception:
    USE_WEBDRIVER_MANAGER = False


def capture_agenda(url: str, output: str, headless: bool = False):
    logging.info("Iniciando captura de agenda")
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument('--headless')
    # Inicializa o Chrome (tenta usar webdriver-manager se disponível)
    if USE_WEBDRIVER_MANAGER:
        driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
    else:
        driver = webdriver.Chrome(options=options)

    try:
        driver.get(url)
        wait = WebDriverWait(driver, 20)
        tabela = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.fc-scrollgrid.fc-scrollgrid-liquid")))
        html_tabela = tabela.get_attribute('outerHTML')
        with open(output, "w", encoding="utf-8") as f:
            f.write(html_tabela)
        logging.info("Tabela salva em %s", output)
    finally:
        driver.quit()


def main():
    parser = argparse.ArgumentParser(description="Captura tabela de agenda do site TJ-RJ e salva em HTML")
    parser.add_argument('--url', '-u', default="https://www3.tjrj.jus.br/agendaweb/#/sessoesJulgamento/2grau")
    parser.add_argument('--output', '-o', default='agenda_tabela.html')
    parser.add_argument('--headless', action='store_true', help='Executar navegador em modo headless')
    parser.add_argument('--wait', action='store_true', help='Aguarda tecla antes de fechar (útil ao clicar no .py)')
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

    try:
        capture_agenda(args.url, args.output, headless=args.headless)
        logging.info('Captura concluída com sucesso')
    except Exception as e:
        logging.exception('Erro durante a captura: %s', e)
    finally:
        if args.wait or not sys.stdout.isatty():
            # Ao executar via clique duplo, frequentemente queremos ver o que aconteceu
            try:
                input('\nPressione Enter para sair...')
            except Exception:
                # fallback: pausa breve para visualizar a saída
                sleep(2)


if __name__ == '__main__':
    main()