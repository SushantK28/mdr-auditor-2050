from safety_db import query_recalls_by_device

def test_query_recalls_finds_stent_recall():
    recalls = query_recalls_by_device("C-Flex Double Pigtail Ureteral Stent")
    assert len(recalls) > 0
    assert recalls[0]["manufacturer"] == "Cook Inc."
    assert "stiffness" in recalls[0]["reason"].lower()

def test_query_recalls_returns_empty_for_unknown():
    recalls = query_recalls_by_device("Unknown Device XYZ")
    assert len(recalls) == 0
