from fileinput import filename

import logging
from logging.handlers import RotatingFileHandler


logger = logging.getLogger()

logger.setLevel(logging.DEBUG)

file_handler = RotatingFileHandler( r'C:\Users\BENLIN\Desktop\Algo_project\newfile.log',
    maxBytes=5 * 1024 * 1024,
    backupCount=3,
    encoding='utf-8')
file_handler.setLevel(logging.CRITICAL)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

formatter = logging.Formatter( '%(asctime)s - %(levelname)s - %(message)s',
                               datefmt='%H-%M-%S')

file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(console_handler)

# logging.basicConfig(filename=r'C:\Users\BENLIN\Desktop\Algo_project\newfile.log',
#                     filemode='w',
#                     format='%(asctime)s - %(levelname)s - %(message)s',
#                     datefmt='%H-%M-%S',
#                     level=logging.WARNING,
#                     encoding='utf-8')

logging.critical('critical msg')
logging.error("ERROR")
logging.warning("WARNING")
logging.info("INFO")
logging.debug("DEBUG")