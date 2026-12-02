"""
Given the list below, write two functions to fetch the sixth element from the
list: one using the LBYL approach and another using the AFNP approach. In both
cases, the function should return None when the element isn't found.
"""

numbers = [1, 2, 3, 4, 5]


def lybl(num_list):
    if len(num_list) > 5:
        return num_list[5]
    return None


def afnp(num_list):
    try:
        return num_list[5]
    except IndexError:
        return None


print(lybl(numbers))
print(afnp(numbers))
