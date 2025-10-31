from calc import add,sub,mul

def test_add():
    assert add(2,5)==7

def test_mul():
    assert mul(5,3)==15

def test_sub():
    res=sub(5,4)
    assert res==1