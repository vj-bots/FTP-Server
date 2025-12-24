import time
import os
import schedule
import datetime

PATH = '/home/ftpuser/uploads/'
COMMAND = f"find {PATH} -type f -iname '*.jpg' -delete"
def clear_ftp():
	if datetime.datetime.now().hour >= 21 and datetime.datetime.now().hour < 4:
		return
	print(f'Deletando arquivos da pasta {PATH}')
	os.system(COMMAND)
	print(f'{time.strftime("%X")} Arquivos deletados com sucesso!')
if __name__ == '__main__':
	schedule.every(5).minutes.do(clear_ftp)
	while True:
	  schedule.run_pending()
	  time.sleep(1)
	  print(f'{time.strftime("%X")} Aguardando o 5 minutos!',end='\r')
