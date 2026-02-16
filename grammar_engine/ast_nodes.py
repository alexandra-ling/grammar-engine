from typing import Any, Optional
from dataclasses import dataclass

@dataclass
class NP:
    text: str

@dataclass
class VP:
    aux: Optional[str]
    verb: Optional[str]
    obj: Optional[Any]
    complement: Optional[Any]

@dataclass
class Sentence:
    subject: NP
    predicate: Any
    tense: str
    aspect: str

@dataclass
class Negation:
    clause: Any
