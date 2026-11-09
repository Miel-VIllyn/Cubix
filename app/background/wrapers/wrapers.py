from threading import Thread
from multiprocessing import Process

def Threaded(func):
    def threading_wrapper(*args, **kwargs):
        thread = Thread(target= func, args= args, kwargs= kwargs)
        thread.start()
        return thread
    return threading_wrapper

def Processes(func):
    def process_wrapper(*args, **kwargs):
        process = Process(target=func, args= args, kwargs= kwargs)
        process.start()
        return process
    return process_wrapper