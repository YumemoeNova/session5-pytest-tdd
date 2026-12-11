import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from python_exercises import (
    ToDo,
    difference_set,
    find_duplicates,
    flatten_list_once,
    merge_dicts,
    square_tuple,
)


def test_find_duplicates():
    result = find_duplicates([1, 2, 2, 2, 3, 4, 4, 5])
    assert sorted(result) == [2, 4]
    assert find_duplicates([1, 2, 3]) == []
    assert find_duplicates([[1], [2], [1]]) == [[1]]


def test_difference_set():
    assert difference_set({1, 2, 3}, {2, 3, 4}) == {1}
    assert difference_set({1}, {1}) == set()


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ((1, 2, 3), (1, 4, 9)),
        ((), ()),
    ],
    ids=["three-numbers", "empty-tuple"],
)
def test_square_tuple(numbers, expected):
    assert square_tuple(numbers) == expected


def test_merge_dicts():
    d1 = {"a": 1, "b": 2}
    d2 = {"b": 3, "c": 4}
    assert merge_dicts(d1, d2) == {"a": 1, "b": 5, "c": 4}
    assert d1 == {"a": 1, "b": 2}
    assert d2 == {"b": 3, "c": 4}


def test_todo_class():
    todo = ToDo()
    todo.add_task("task1")
    todo.add_task("task2")
    assert todo.list_tasks() == ["task1", "task2"]

    todo.remove_task("task1")
    todo.remove_task("missing")
    tasks = todo.list_tasks()
    assert tasks == ["task2"]

    tasks.append("outside")
    assert todo.list_tasks() == ["task2"]


def test_flatten_list_once():
    assert flatten_list_once([[1, 2], [3, 4], 5]) == [1, 2, 3, 4, 5]
    assert flatten_list_once([]) == []
    assert flatten_list_once([[[1]], 2]) == [[1], 2]
