from app.domain.models import PreflopSpot
from app.services.position import get_position


class PreflopSpotDetector:
    def detect(self, hand):
        hero_position = get_position(hand.hero_seat, hand.button_seat)

        stack_bb = round(hand.hero_stack_chips / hand.big_blind, 1)

        facing_action = "folded_to_hero"
        hero_action = "unknown"

        for action in hand.actions:
            if action.startswith("Hero:"):
                if "folds" in action:
                    hero_action = "fold"
                elif "raises" in action and "all-in" in action:
                    hero_action = "jam"
                elif "raises" in action:
                    hero_action = "raise"
                elif "calls" in action:
                    hero_action = "call"
            else:
                if "raises" in action:
                    facing_action = "open"

        return PreflopSpot(
            hand_id=hand.hand_id,
            hero_position=hero_position,
            stack_bb=stack_bb,
            facing_action=facing_action,
            hero_action=hero_action,
        )
