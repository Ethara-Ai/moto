def find_duplicates(input_list: list[str]) -> list[str]:
    input_list_copy = input_list.copy()
    while len(input_list_copy) > 0:
        # start at front of list
        item = input_list_copy.pop(0)
        if item in input_list_copy:
            return [item, item]
    return []


def find_path_overlaps(input_list: list[str]) -> list[str]:
    pass
