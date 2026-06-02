import logging

def get_logger(name=None):
    if name is None:
        name=__name__
    return logging.getLogger(name)

#提供一个默认的logger实例
logger=get_logger()