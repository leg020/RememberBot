

def create_table_by_class(dataclass, references_list=[]):
    string = ''
    for index, i in enumerate(dataclass.__dict__):
        string = f"{string}{i} {dataclass.__dict__[i]}"
        if not (index == len(dataclass.__dict__) - 1):
            string = f"{string}, "
    for ref in references_list:
        string = string + ref
    string = f"CREATE TABLE {dataclass.__class__.__name__}({string})"
    return string


def insert_into_table_by_class(dataclass):
    string = ""
    for index, i in enumerate(dataclass.__dict__):
        string = f"{string}'{dataclass.__dict__[i]}'"
        if not (index == len(dataclass.__dict__) - 1):
            string = f"{string}, "
    string = f"INSERT INTO {dataclass.__class__.__name__} VALUES ({string})"
    return string


def select_from_table_by_class(dataclass, kwargs):
    string = ''
    for index, i in enumerate(dataclass.__dict__):
        string = f"{string}{i}"
        if not (index == len(dataclass.__dict__) - 1):
            string = f"{string}, "
    string = f"SELECT {string} FROM {dataclass.__class__.__name__}"
    if len(kwargs.keys()) != 0:
        string = f'{string} WHERE'
        for index, i in enumerate(kwargs):
            if isinstance(i, int):
                string = f'{string} {i}={kwargs[i]}'
            else:
                string = f"{string} {i}='{kwargs[i]}'"
            if not (index == len(kwargs) - 1):
                string = f"{string} AND"
    return string


def update_in_table_by_class(dataclass, kwargs):
    string = f'UPDATE {dataclass.__class__.__name__}'
    string = f'{string} SET'
    for index, i in enumerate(dataclass.__dict__):
        if isinstance(i, int):
            string = f"{string} {i}={dataclass.__dict__[i]}"
        else:
            string = f"{string} {i}='{dataclass.__dict__[i]}'"
        if not (index == len(dataclass.__dict__) - 1):
            string = f"{string},"
    if len(kwargs.keys()) != 0:
        string = f'{string} WHERE'
        for index, i in enumerate(kwargs):
            param = kwargs[i]
            if isinstance(param, str):
                param = f"'{param}'"
            string = f'{string} {i}={param}'
            if not (index == len(kwargs) - 1):
                string = f"{string} AND"
    return string


def delete_from_table_by_class(dataclass, kwargs):
    string = f'DELETE FROM {dataclass.__class__.__name__}'
    string = f'{string} WHERE'
    for index, i in enumerate(kwargs):
        string = f'{string} {i}={kwargs[i]}'
        if not (index == len(kwargs) - 1):
            string = f"{string} AND"
    return string
