from app.parsers.gg.parser import GGHandParser


def test_parse_single_hand():
    with open("tests/fixtures/hand.txt") as f:
        text = f.read()

    parser = GGHandParser()
    hands = parser.parse_file(text)

    assert len(hands) == 1
    assert hands[0].hero_hand is not None
