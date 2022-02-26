class GeoParser:


    __slots__ = ['__url','__result','__category']

    def __init__(self):
        self.__url= __url='https://coinmap.org/api/v1/venues/'
        self.__result=dict()
        self.__category=" "

    @property
    def Geo(self):
        return self.__category

    @Geo.setter
    def Geo(self,category):
        self.__category=GeoParser.__typeTest(category)

    @staticmethod
    def __typeTest(value):
        if isinstance(value, str):
            return value
        else:
            return   TypeError("ff")



x=GeoParser()
print(x.Geo)
x.Geo=1
print(x.Geo)


y=GeoParser()
print(y.Geo)
y.Geo='Transport'
print(y.Geo)





