def water_jug():
    x, y = 0, 0
    while x != 2:
        if x == 0:
            x = 4
        elif y < 3:
            amount = min(x, 3 - y)
            x -= amount
            y += amount
        else:
            y = 0
        print("4 Gallon Jug:", x,
              "3 Gallon Jug:", y)
water_jug()
