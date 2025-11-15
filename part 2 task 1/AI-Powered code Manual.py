from operator import itemgetter

def sort_list_of_dicts(data_list, sort_key, reverse_order=False):
  """
  Sorts a list of dictionaries by the value of a specified key.
  """
  return sorted(data_list, key=itemgetter(sort_key), reverse=reverse_order)

# Example usage:
employees = [
    {'name': 'Alice', 'age': 30, 'dept': 'HR'},
    {'name': 'Bob', 'age': 25, 'dept': 'Engineering'},
    {'name': 'Charlie', 'age': 35, 'dept': 'HR'}
]

sorted_by_age = sort_list_of_dicts(employees, 'age')
print(sorted_by_age)