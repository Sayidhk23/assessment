signal = ('RED','YELLOW','GREEN')
emergency = True
name= input('Enter the signal OR Emergency situation : ').upper()


for i in signal:
    if name == emergency:
        print('IMMEDIATE GREEN')
    else:
        if name == 'RED':
            print('STOP')
        elif name == 'YELLOW':
            print('PREPARE TO STOP')
        elif name == 'GREEN':
            print('GO')
        else:
            print('INVALID SIGNAL')


