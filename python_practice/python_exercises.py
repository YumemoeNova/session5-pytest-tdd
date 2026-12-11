def find_duplicates(lst):
    """Return each element that appears more than once."""
    seen = []
    duplicates = []
    for element in lst:
        if element not in seen:
            seen.append(element)
        elif element not in duplicates:
            duplicates.append(element)
    return duplicates


def difference_set(a, b):
    """Return the elements that occur only in the first set."""
    return a - b


def square_tuple(tpl):
    """Return a tuple containing the square of each number."""
    return tuple(number ** 2 for number in tpl)


def merge_dicts(d1, d2):
    """Return a new dictionary, adding values for shared keys."""
    merged = d1.copy()
    for key, value in d2.items():
        if key in merged:
            merged[key] += value
        else:
            merged[key] = value
    return merged


class ToDo:
    """Store tasks in the order they were added."""

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        return self.tasks.copy()


def flatten_list_once(lst):
    """Expand list elements by one level, preserving order."""
    flattened = []
    for element in lst:
        if isinstance(element, list):
            flattened.extend(element)
        else:
            flattened.append(element)
    return flattened
