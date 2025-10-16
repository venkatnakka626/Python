from loguru import logger
import logging
logging.basicConfig(level=logging.DEBUG,filename="text.log",
                    format="%(asctime)s:%(levelname)s : %(message)s"
                    )
class Operation:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        
    def add(self):
        print(self.a+self.b)
        logger.debug(self.a+self.b) 
        logging.debug(self.a+self.b)
    def sub(self):
        print(self.a-self.b)
        logger.warning(self.a - self.b)
        logging.warning(self.a - self.b)

op1=Operation(2,3)

op1.add()
# logger.add('file_{time}.log',level="TRACE",rotation="100 MB")
op1.sub()