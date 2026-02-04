from dataclasses import dataclass
from typing import Optional


@dataclass
class ParsedHand:
    hand_id: str
    tournament_id: str
    hero_name: str
    hero_seat: int
    button_seat: int
    big_blind: int
    hero_stack_chips: int
    hero_hand: Optional[str]
    actions: list[str]


@dataclass
class PreflopSpot:
    hand_id: str
    hero_position: str
    stack_bb: float
    facing_action: str
    hero_action: str
