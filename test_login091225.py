class TestLogin:

    @classmethod  # method name should be setup_class and teardown_class
    def setup_class(cls):
        print("\ngmail signing")

    @classmethod
    def teardown_class(cls):
        print("gmail signout")

    def setup_method(self): # method name should be setup_method and teardown_method
        print(">> setup_method")

    def teardown_method(self):
        print("<< teardown_method")

    def test_valid_user(self):
        print("valid user login")
        assert True

    def test_invalid_user(self):
        print("inValid user login")
        assert False

