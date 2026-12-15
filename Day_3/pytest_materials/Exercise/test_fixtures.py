import pytest


@pytest.fixture()
def sample_list():
    """простой список"""
    return [1, 2, 3]


@pytest.fixture()
def sample_dict():
    """Простой словарь для pytest --fixtures"""
    return {"name": "Alice", "age": 20}


@pytest.fixture(scope="module")
def sample_tuple():
    """Возвращает кортеж"""
    print("\nСоздаём кортеж")
    yield (10, 20, 30)
    print("\nЗавершаем работу с кортежем")


def test_list_type_and_length(sample_list):
    assert isinstance(sample_list, list)
    assert len(sample_list) == 3


def test_list_content(sample_list):
    assert sample_list == [1, 2, 3]


def test_dict_structure(sample_dict):
    assert isinstance(sample_dict, dict)
    assert "name" in sample_dict
    assert "age" in sample_dict


def test_dict_values(sample_dict):
    assert sample_dict["name"] == "Alice"
    assert sample_dict["age"] == 20


def test_tuple_type_and_length(sample_tuple):
    assert isinstance(sample_tuple, tuple)
    assert len(sample_tuple) == 3


def test_tuple_content(sample_tuple):
    assert sample_tuple[0] == 10
    assert sample_tuple[-1] == 30