import random
def otomatik(kere):
    kırmızı=0
    mavi=0
    for i in range(kere):
        x=random.random()
        y=random.random()

        if (x**2+y**2)<1:
            kırmızı+=1
        else:
            mavi+=1
        sonuç=kırmızı/mavi
        print(kırmızı)
        print(mavi)
        return sonuç
    print(otomatik(1000))

