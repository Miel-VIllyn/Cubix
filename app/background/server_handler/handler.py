from background.wrapers.wrapers import Processes
from background.subprocess_handler.subprocess import Terminal
from background.static_data_types.dataclasses import ServerInfo, State
import datetime

class Server:
    def __init__(self, name:str, address:tuple[str, ...]) -> None:
        self.data_obj = ServerInfo(
            name,
            address,
            State(
                State.States.DEAD,
                datetime.datetime.now()
            ),
            Terminal()
        )

    def stop(self):
        pass

    def start(self):
        pass
    
    @Processes
    def main(self) -> None:
        pass