def factirial(x):
    """this is a recuisive function"""
    if x==0 or x==1:
        return 1
    else:
        return x*factirial(x-1)
print(factirial.__doc__)
print("the factirial of  5 is",factirial(5))