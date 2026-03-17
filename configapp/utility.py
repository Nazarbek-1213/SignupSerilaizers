import re


phone_regex=re.compile(f'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$')

def regex_func(user_input):
    if re.fullmatch(user_input,phone_regex):
        data='phone'
    else:
        data={
            'succes':False,
            'messege':'tel raqam xato'
        }

        raise ValueError(data)
    return data