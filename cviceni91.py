def prevod_c_na_f(c):
    f = c * 9/5 + 32
    return f


def test_prevod_c_na_f():
    assert prevod_c_na_f(100) == 212
    assert prevod_c_na_f(0) == 32

    #°F = (°C × 1,8) + 32 (nebo °F = 9/5 × °C + 32) (v parametru byly místo c stupně ale když tam napíšu c tak nemusím 
    # psát do jiného řádku c = stupne aby program věděl že pod c je parametr stupne)