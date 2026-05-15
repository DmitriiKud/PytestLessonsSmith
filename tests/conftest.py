import pytest

@pytest.fixture()
def set_up():
    print("\nВход в систему выполнен")
    yield
    print("\nВыход из системы выполнен")

@pytest.fixture(scope="module")
def module_set_up():
    print("\nНачало модуля")
    yield
    print("Конец модуля")

@pytest.fixture(scope="function")
def func_set_up():
    print("\nНачало функции")
    yield
    print("\nКонец функции")

