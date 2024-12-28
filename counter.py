class Counter:
    '''класс счетчик
    start_value - изначальньное значение
    value - текущее значение
    '''
    def __init__(self, start_value : int | float) -> None:
        self.value : int | float = start_value
        self.start_value : int | float = start_value
    
    def reset(self) -> None:
        '''сброс текущего значения до начального'''
        self.value = self.start_value
    
    def add(self, add_value : int | float) -> None:
        '''изменение текущего значения на данное число'''
        self.value += add_value

    def get(self) -> int | float: 
        return self.value
    