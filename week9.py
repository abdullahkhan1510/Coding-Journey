def total(gal,sic,knu):
    return(gal*17+sic)*29+knu

coins = [100,50,25]
print("Total:", total(*coins))