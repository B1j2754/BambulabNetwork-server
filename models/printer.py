from enum import Enum
from pydantic import BaseModel
from bambulabs_api.states_info import GcodeState, PrintStatus
from bambulabs_api.printer_info import NozzleType

class PrinterNozzle(BaseModel):
    type: NozzleType
    diameter: float
    temp: float

class PrintType(str, Enum):
    CLOUD = "cloud"
    LOCAL = "local"

class CurrentPrintState(BaseModel):
    current_layer: int
    total_layer: int
    percentage_complete: int
    file_name: str
    print_type: PrintType
    status: PrintStatus

class PrinterState(BaseModel):
    id: str
    status: GcodeState
    print_speed: int
    nozzle: PrinterNozzle
    print_state: CurrentPrintState
    light: bool
    bed_temp: float
    chamber_temp: float