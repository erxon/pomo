from dataclasses import dataclass
from typing import List, Optional

@dataclass
class User:
    id: int
    name: str
    password: str

@dataclass
class Task:
    id: int
    name: str
    description: str
    