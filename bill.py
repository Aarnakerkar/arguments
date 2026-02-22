def bill(total,tip):
    t=total*(1+0.01*tip)
    t=round(t,2)
    print("plese pay",t)
bill(150,20)