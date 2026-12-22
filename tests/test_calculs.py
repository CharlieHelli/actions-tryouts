from calculs import calculer_moyenne


def test_moyenne_simple():
    assert calculer_moyenne([10, 20]) == 15


def test_une_seule_note():
    assert calculer_moyenne([12]) == 12