def dec_to_bin(cislo):
    decimal = int(cislo)
    binarni = ""
    if decimal == 0:
        binarni = "0"
        return binarni
    else:
        while decimal > 0:
            b = decimal % 2                  
            binarni = str(b) + binarni 
            decimal = decimal // 2  

    return binarni
    # funkce prevede cislo na binarni reprezentaci (cislo muze byt str i int!!!)
    # 7 -> "111"
    # 5 -> "101"


def test_bin_to_dec():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"