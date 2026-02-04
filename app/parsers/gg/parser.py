import re
from app.domain.models import ParsedHand, PreflopSpot


class GGHandParser:
    def parse_file(self, text: str) -> list[ParsedHand]:
        hands_raw = text.split("\n\n\n")
        hands = []

        for raw_hand in hands_raw:
            if raw_hand.strip():
                hands.append(self.parse_hand(raw_hand))

        return hands

    def parse_hand(self, raw_hand: str) -> ParsedHand:
        hand_id = self._extract(r"Poker Hand #(\S+)", raw_hand)
        tournament_id = self._extract(r"Tournament #(\d+)", raw_hand)

        hero_seat = int(self._extract(r"Seat (\d+): Hero", raw_hand))
        button_seat = int(self._extract(r"Seat #(\d+) is the button", raw_hand))

        big_blind = int(self._extract(r"Hero: posts big blind ([\d,]+)", raw_hand).replace(",", ""))
        hero_stack = int(self._extract(r"Hero \(([\d,]+) in chips\)", raw_hand).replace(",", ""))

        hero_hand_match = re.search(r"Dealt to Hero \[([^\]]+)\]", raw_hand)
        hero_hand = hero_hand_match.group(1) if hero_hand_match else None

        actions = []
        for line in raw_hand.splitlines():
            if ":" in line and "***" not in line:
                actions.append(line.strip())

        return ParsedHand(
            hand_id=hand_id,
            tournament_id=tournament_id,
            hero_name="Hero",
            hero_seat=hero_seat,
            button_seat=button_seat,
            big_blind=big_blind,
            hero_stack_chips=hero_stack,
            hero_hand=hero_hand,
            actions=actions,
        )

    def _extract(self, pattern: str, text: str) -> str:
        match = re.search(pattern, text)
        if not match:
            raise ValueError(f"Pattern not found: {pattern}")
        return match.group(1)
