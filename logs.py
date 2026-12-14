import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("My Best App")
logger.setLevel(logging.DEBUG)

fileHandler = RotatingFileHandler(
    "MyTextLog.log",
    maxBytes=1024*1024*5,
    backupCount=5,
    encoding="utf-8"
    )


consoleHand = logging.StreamHandler()

formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

fileHandler.setLevel(logging.DEBUG)
consoleHand.setLevel(logging.ERROR)

fileHandler.setFormatter(formatter)
consoleHand.setFormatter(formatter)

logger.addHandler(fileHandler)
logger.addHandler(consoleHand)

"""
logging.basicConfig(
    filename="MyTextLog.log",
    encoding="utf-8",
    level = logging.DEBUG,
    format= "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S"
)
"""
for i in range (-5000,5000):
    logger.debug('Start'+str(i))
    logger.info('task 1'+str(i))
    logger.warning('task 2'+str(i))
    logger.warning('task 3'+str(i))
    try:
        result = 1 / i
    except ZeroDivisionError:
        logger.exception("Ошибка при вычислении")
    logger.warning('Error'+str(i))
    logger.debug('End'+str(i))


"""
print('Start')

print('task 1')
print('task 2')
print('task 3')
print('Error')

print('End')
"""
