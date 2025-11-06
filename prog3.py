class India():
    def capital(self):
        print("New Delhi is the capital of India")
    def language(self):
        print("Hindi is widley spoken")
    def type(self):
        print("India is developing")

class Panama():
    def capital(self):
        print("Panama city is the capital of Panama")
    def language(self):
        print("Spanish is widley spoken")
    def type(self):
        print("Panama is developing")

obj_ind = India()
Obj_pan = Panama()

for country in (obj_ind, Obj_pan):
    country.capital()
    country.language()
    country.type()