
class Data:
    """Data Class"""
    d_id = 10


class SubData(Data):
    """SubData Class"""
    sd_id = 20


for cls in (Data, SubData):
    print(cls.__class__)
    print(cls.__bases__)
    print(cls.__dict__)
    print(cls.__doc__)