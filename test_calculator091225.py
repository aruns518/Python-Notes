import random
import pytest
#Looks for files named test_*.py or *_test.py

#Finds functions prefixed with test_

def add(a, b):
    return a + b

def sub(a,b):
    return a-b

def not_equal(a,b):
    return a!=b

@pytest.mark.xfail(reason="BUG-1234: off-by-one error", strict=True)
@pytest.mark.smoke
def test_add():
    assert add(2, 3) == 6

@pytest.mark.skip(reason="Feature under redesign")
@pytest.mark.smoke
def test_add2():
    assert add(2, 3) == 5

def test_sub():
    assert sub(3,2) ==1
    assert sub(5,2) ==3
    assert sub(4,2) ==2

def not_equal_test(): # it wont detect as test is at the end
    assert not_equal(2, 3) == True
    assert not_equal(2, 2) == False

def test_not_equal(): # 
    assert not_equal(2, 3)
    assert not_equal(2, 2)

def test_assert():
    a,b = 8,9
    assert a != b
    # pytest.assume(a>b)
    # pytest.assume(a==b)

    assert a > b  #❌ Will fail, as 8 is not greater than 9 and subsequent assertions will not be executed
    assert a >= b
    assert a < b
    assert a <= b
    assert True
    assert not False
    assert 'admin' in ['admin', 'user', 'guest']
    assert 5 not in [1, 2, 3]
    assert 'hello' in 'hello world'
    assert 'bye' not in 'hello world'
    assert "teacher" == "admin", "User does not have admin rights"
    assert {"id": 1, "name": "test"} == {"id": 1, "name": "test"}  # ✅
    assert [1, 2, 3] == [1, 2, 4]  # ❌ Shows element-wise difference

@pytest.fixture #pytest -v -s -k "browser"
def start_browser():
    print("\n launch browser")
    return "Chrome"

def test_browser(start_browser):
    print(f"{start_browser} browser launched")
    assert start_browser == "Chrome"

@pytest.fixture  #pytest -v -s -m "chrome"
def chrome_session():
    browser = "chrome"
    print(f"\n{browser} launched")
    yield browser
    print(f"{browser} closed")

@pytest.mark.chrome
def test_google(chrome_session):
    print(f"{chrome_session} launched and test google")

@pytest.mark.chrome
def test_gmail(chrome_session):
    print(f"{chrome_session} launched and test gmail")

#pytest -v -s -k "conf"
def test_conf(test_data):
    print("\n test conftest")
    print(test_data["username"])
    print(test_data["password"])

def divide(a,b):
    return a/b

@pytest.mark.parametrize("a,b",[
    (8,2),
    (9,1),
    (4,-2),
    (9,0)
])
def test_divide(a,b):
    assert divide(a,b) ==a/b

@pytest.mark.parametrize("word", ["apple", "banana", "cherry"])
def test_length(word):
    print(f"{word} length is {len(word)}")
    assert len(word) >= 5

@pytest.mark.parametrize("user", [
    {"username1": "admin", "role": "super"},
    {"username": "guest", "role": "read-only"}
])
def test_user_roles(user):
    print(f"\n{user}")
    assert "username1" in user

#Parametrize + Fixtures Together  pytest -v -s -k "launch"
@pytest.mark.parametrize("browser", ["chrome", "firefox"], ids=["chrome134", "firefox180"])
def test_launch(browser, test_data):
    print(f"Launching test in {browser}")

# pytest -v -s .\test_calculator.py::test_divide_by_zero
def divide(x, y):
    return x / y

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        print("inside exception block")
        divide(10, 0)
        print("after exception") # it wont execute

# @pytest.mark.flaky(reruns=2)
def test_sometimes_fails():
    assert random.choice([True, False])

# pytest -v -s .\test_calculator.py::test_fixture
@pytest.fixture(autouse=True)
def fixture_autouse():
    print("\nfixture auto use is True")
    return "a"

def test_fixture():
    print("testing fixture auto use")

#pytest -v -s .\test_calculator.py::test_params
@pytest.fixture(params=["Chrome","Firefox"])
def launch_browser(request):
    print(f"launching browser{request.param}")

def test_params():
    print("testing fixture auto use")

@pytest.mark.parametrize("a",[1,2,3])
@pytest.mark.parametrize("b",[4,5,6])
def test_multi_parametrize(a,b):
    print(f"sum is {a+b}")



