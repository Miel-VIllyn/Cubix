import subprocess

class Terminal:
    def __init__(self) -> None:
        self.pipe_in = subprocess.PIPE
        self.pipe_out = subprocess.PIPE
        self.running_process:subprocess.CompletedProcess|None =  None

    def output(self) -> str:
        if self.running_process is None:
            return "Process is not running ..."

    def input(self, input:str) -> int:
        if self.running_process is None:
            return 7
        

    def __repr__(self) -> str:
        return ""

    def __str__(self) -> str:
        return self.__repr__()