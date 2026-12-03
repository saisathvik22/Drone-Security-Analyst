
from src.detection import detect_objects
from src.alerts import generate_alert


def test_truck_detection():
    result = detect_objects("Blue truck entered the gate")
    assert "Truck" in result


def test_person_detection():
    result = detect_objects("Two people walking")
    assert "Person" in result


def test_midnight_alert():
    result = generate_alert(
        "00:01",
        "Person standing near the gate"
    )
    assert len(result) > 0


if __name__ == "__main__":
    test_truck_detection()
    test_person_detection()
    test_midnight_alert()

    print("All tests passed successfully!")
