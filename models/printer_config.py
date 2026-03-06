from enum import Enum
from pydantic import BaseModel, IPvAnyAddress

class PrinterConfig(BaseModel):
    ip: IPvAnyAddress
    serial: str
    access_code: str