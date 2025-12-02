force = 'a'
volume = 'b'
speed = 'c'
momentum = 'd'
acceleration = 'e'

print(  'a = force'
        'b = volume'
        'c = speed'
        'd = momentum' 
        'e = acceleration')

user=input("enter which formula you want: ")
if user == force:
    mass = int(input('enter mass'))
    acceleration = int(input('enter acceleration'))
    force = mass*acceleration
    print(force)
elif user == volume:
    length = int(input('enter length'))
    breadth = int(input('enter breadth'))
    height = int(input('enter height'))
    volume = length*breadth*height
    print(volume)

elif user == speed:
    distance = int(input('enter distance'))
    time = int(input('enter time'))
    speed = distance/time
    print(speed)

elif user == momentum:
    mass = int(input('enter mass'))
    velocity = int(input('enter velocity'))
    momentum = mass*velocity
    print(momentum)

elif user == acceleration:
    velocity = int(input('enter velocity'))
    time = int(input('enter time'))
    acceleration = velocity/time
    print(acceleration)












