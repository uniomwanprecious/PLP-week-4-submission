# Code generate by github copilot
def sort_dict_list_by_key(data, key):
    """
    Sorts a list of dictionaries by a specified key.

    Parameters:
    data (list): A list of dictionaries to be sorted.
    key (str): The key in the dictionaries to sort by.

    Returns:
    list: A new list of dictionaries sorted by the specified key.
    """
    return sorted(data, key=lambda x: x[key])                   