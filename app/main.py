from app.parsers.gg.parser import GGHandParser
from app.services.spot_detector import PreflopSpotDetector

def main():
    with open("hand.txt", "r") as f:
        text = f.read()

    parser = GGHandParser()
    detector = PreflopSpotDetector()

    hands = parser.parse_file(text)

    for h in hands:
        spot = detector.detect(h)
        print("----")
        print("Hand:", spot.hand_id)
        print("Position:", spot.hero_position)
        print("Stack:", spot.stack_bb, "bb")
        print("Facing:", spot.facing_action)
        print("Action:", spot.hero_action)

if __name__ == "__main__":
    main()
