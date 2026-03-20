def get_summary(n1,n2):
    s = n1 + n2
    c = 2
    a = s/c
    return {"count": c,"sum": s, "average": a} #not returning 3 numbers; its a tuple with  numbers


def main():
    print(f'{get_summary(123, 456)}')

main()

# Same code with by using sum


def get_summary(*args):
    print(f'{type(args)=}')
    print(f'{args = }')
    s = sum(args)
    c = len(args)
    a = s/c
    return {"count": c,"sum": s, "average": a} #not returning 3 numbers; its a tuple with  numbers


def main():
    print(f'{get_summary(123, 456,748)}')
    print(f'{get_summary(12, 45)}')
    print(f'{get_summary(10, 20, 30, 40, 50, 60)}')
main()

# list comprehension

def get_summary(*args):
    # print(f'{type(args)=}')
    # print(f'{args = }')
    args = [a for a in args if type(a) in (int, float)]
    s = sum(args)
    c = len(args)
    a = s/c
    return {"count": c,"sum": s, "average": a} #not returning 3 numbers; its a tuple with  numbers


def main():
    print(f'{get_summary(123, 456,748)}')
    print(f'{get_summary(12, 45)}')
    print(f'{get_summary(10, 20, 30, 40, 50, 60)}')
    print(f'{get_summary(10, 20, 'vinod', 44.5, 'kumar', 49, 659)}')
main()

