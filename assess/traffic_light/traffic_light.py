signal = ('RED','YELLOW','GREEN')
name= input('Enter the signal OR Emergency situation : ').upper()


if name == 'EMERGENCY':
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



