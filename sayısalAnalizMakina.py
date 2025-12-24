#trapez yöntemi
def trapez_yontemi(f, a, b, n):
    h = (b-a) /n
    y = [f(a+i*h) for i in range (n+1)]
    toplam = 0.5 * h* (y[0]+y[n])
    for i in range (1,n):
        toplam += h* y[i]
    return toplam

#simpson yöntemi
def simpson_yontemi(f,a,b,n):
    if n % 2 == 1:
        raise ValueError("Simson yöntemi için n çift olmalıdır.")
    h = (b-a) /n
    y = [f(a+i*h) for i in range (n+1)]

    toplam = (h/3) * (y[0] + y[n])

    for i in range (1,n,2):
        toplam += (4*h/3) * y[i]
    for i in range (2,n-1,2):
        toplam += (2*h/3) * y[i]
    return toplam