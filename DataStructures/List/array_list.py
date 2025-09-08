def new_list():
    newlist = {
        "elements": [],
        "size": 0
    }
    return newlist

def get_element(my_list, index):
    
    return my_list["elements"][index]

def is_present(my_list, element, cmp_function):
    
    size = my_list["size"]
    if size > 0:
        keyexist = False
        for keypos in range(0, size):
            info = my_list["elements"][keypos]
            if cmp_function(element, info) == 0:
                keyexist = True
                break
        if keyexist:
            return keypos
    return -1

def add_first(my_list, element):
    
    n_list = my_list
    n_list["elements"].insert(0, element)
    n_list["size"] += 1
    return n_list

def add_last(my_list, element):
    
    n_list = my_list
    n_list["elements"].append(element)
    n_list["size"] += 1
    return n_list

def size(my_list):
    size = my_list["size"]
    return size

def first_element(my_list):
    
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    return my_list["elements"][0]

def is_empty(my_list):
    
    return True if my_list["size"] == 0 else False

def size(my_list):
    
    return my_list["size"]

def last_element(my_list):
    
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    return my_list["elements"][size(my_list) - 1]
    
def delete_element(my_list, pos):
    
    n_list = my_list
    if pos >= size(n_list) or pos < 0:
        raise Exception('IndexError: list index out of range')
    
    n_list["elements"].pop(pos)
    n_list["size"] -= 1
    return n_list
    
def remove_first(my_list):
    
    n_list = my_list
    if is_empty(n_list):
        raise Exception('IndexError: list index out of range')
    
    del_element = n_list["elements"].pop(0)
    n_list["size"] -= 1
    return del_element
    
def remove_last(my_list):
    
    n_list = my_list
    if is_empty(n_list):
        raise Exception('IndexError: list index out of range')
    
    del_element = n_list["elements"].pop(size(n_list) - 1)
    n_list["size"] -= 1
    return del_element
    
def insert_element(my_list, element, pos):
    
    n_list = my_list
    if pos > size(n_list) or pos < 0:
        raise Exception('IndexError: list index out of range')
    
    n_list["elements"].insert(pos, element)
    n_list["size"] += 1
    return n_list
    
def change_info(my_list, pos, new_info):
    
    n_list = my_list
    if pos >= size(n_list) or pos < 0:
        raise Exception('IndexError: list index out of range')
    
    n_list["elements"][pos] = new_info
    return n_list
    
def exchange(my_list, pos_1, pos_2):
    
    n_list = my_list
    if (pos_1 or pos_2) >= size(n_list) or (pos_1 or pos_2) < 0:
        raise Exception('IndexError: list index out of range')
    
    temp = n_list["elements"][pos_1]
    n_list["elements"][pos_1] = n_list["elements"][pos_2]
    n_list["elements"][pos_2] = temp
    return n_list
    
def sub_list(my_list, pos_i, num_elements):
    
    if pos_i >= size(my_list) or pos_i < 0:
        raise Exception('IndexError: list index out of range')
    
    n_list = new_list()
    if pos_i + num_elements > size(my_list):
        n_list["elements"] = my_list["elements"][pos_i:size(my_list)]
        n_list["size"] = size(my_list) - pos_i
        return n_list
    else:
        n_list["elements"] = my_list["elements"][pos_i:pos_i + num_elements]
        n_list["size"] = num_elements
        return n_list