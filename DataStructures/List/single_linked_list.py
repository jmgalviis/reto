def new_list ():
    newlist ={
        "first": None,
        "last": None,
        "size": 0,
    }
    
    return newlist

def get_element(my_list, pos):
    searchpos = 0
    node = my_list["first"]
    while searchpos < pos:
        node = node["next"]
        searchpos += 1
    return node["info"]
        
def is_present(my_list, element, cmp_function):
    is_in_array = False
    temp = my_list["first"]
    count = 0
    while not is_in_array and temp is not None: 
        if cmp_function(element, temp["info"]) == 0:
            is_in_array = True
        else:
            temp - temp["next"]
            count += 1
    if not is_in_array:
        count = -1
    return count

def add_first(my_list, element):
    
    n_list = my_list
    temp = n_list["first"]
    n_list["first"] = {
        "info": element,
        "next": None
    }
    n_list["first"]["next"] = temp
    
    if n_list["last"] == None:
        n_list["last"] = n_list["first"]
    
    n_list["size"] += 1
    return n_list

def add_last(my_list, element):
    
    n_list = my_list
    if n_list["last"] != None:
        n_list["last"]["next"] = {
            "info": element,
            "next": None
        }
        n_list["last"] = n_list["last"]["next"]
    else:
        n_list["first"] = {
            "info": element,
            "next": None
        }
        n_list["last"] = n_list["first"]
    
    n_list["size"] += 1
    return n_list

def size(my_list):
    
    return my_list["size"]

def first_element(my_list):
    
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    return my_list["first"]["info"]

def is_empty(my_list):
    
    return True if (my_list["size"] == 0) else False

def last_element(my_list):
    
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    return my_list["last"]["info"]

def delete_element(my_list, pos):
    
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    
    n_list = my_list
    
    node_bef = n_list["first"]
    node = n_list["first"]
    found = False
    i = 0
    while node is not None and not found:
        if i == pos:
            if node == n_list["first"]:
                n_list["first"] = n_list["first"]["next"]
            else:
                if node == n_list["last"]:
                    n_list["last"] = node_bef
                temp = node["next"]
                node_bef["next"] = temp
            
            node["next"] = None
            n_list["size"] -= 1
            found = True
        node_bef = node
        node = node["next"]
        i += 1
    return n_list

def remove_first(my_list):
    
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    
    node = my_list["first"]["info"]
    my_list["first"] = my_list["first"]["next"]
    my_list["size"] -= 1
    return node

def remove_last(my_list):
    
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    
    del_node = my_list["last"]
    del_node_info = my_list["last"]['info']
    node_before = my_list["first"]
    node = my_list["first"]
    while node is not None:
        if node == del_node:
            node_before["next"] = None
            my_list['last'] = node_before
            my_list['size'] -= 1
        node_before = node
        node = node['next']
    return del_node_info

def insert_element(my_list, element, pos):
    
    if pos < 0 or pos > size(my_list):
        raise Exception('IndexError: list index out of range')
    
    i = 0
    found = False
    node = my_list['first']
    node_before = None
    while node is not None and not found:
        if i == pos:
            if node == my_list['first']:
                my_list = add_first(my_list, element)
                found = True
            else:
                node_before['next'] = {
                    'info': element,
                    'next': node
                }
                my_list['size'] += 1
                found = True
        node_before = node
        node = node['next']
        i += 1
    
    if not found:
        my_list = add_last(my_list, element)
        found = True
    return my_list

def change_info(my_list, pos, new_info):
    
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    
    i = 0
    node = my_list['first']
    found = False
    while node is not None and not found:
        if i == pos:
            node['info'] = new_info
            found = True
        node = node['next']
        i += 1
    return my_list

def exchange(my_list, pos_1, pos_2):
    
    if (pos_1 or pos_2) < 0 or (pos_1 or pos_2) >= size(my_list):
        raise Exception('IndexError: list index out of range')
    
    i = 0
    node = my_list['first']
    changed = False
    temp_node = None
    while node is not None and not changed:
        if i == pos_1 or i == pos_2:
            if temp_node == None:
                temp_node = node
            else:
                temp = node['info']
                node['info'] = temp_node['info']
                temp_node['info'] = temp
                changed = True
        node = node['next']
        i += 1
    return my_list

def sub_list(my_list, pos, num_elements):
    
    if pos < 0  or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    
    n_list = new_list()
    n_node = None
    
    i = 0
    j = num_elements
    node = my_list['first']
    while node is not None and j > 0:
        if i >= pos:
            n_list = add_last(n_list, node['info'])
            if n_node is None:
                n_node = n_list['first']
            n_node = n_node['next']
            j -= 1
        
        node = node['next']
        i += 1
    return n_list