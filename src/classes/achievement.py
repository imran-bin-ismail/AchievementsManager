from rich.live import Live
from rich.table import Table
from rich.layout import Layout

class Achievement:
    def __init__(self, name:str, description:str):
        self.name = name
        self.description = description
    
    def get_interface(self) -> Layout:
        details = Table()
        
        details.add_column("Name")
        details.add_column("Live")
        
        details.add_row(self.name, self.description)
        
        return Layout(details, name="Achievement")
