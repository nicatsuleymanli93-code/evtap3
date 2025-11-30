class servis:
    def __init__(self, servis_brand):
        self.servis_brand = servis_brand

    def company(self):
        print(f"servis company: {self.servis_brand} ")


class Human:
    def __init__(self, ad, servis):
        self.ad = ad
        self.servis = servis

    def go_toservis(self):
        print(f"{self.ad} is going to Servis called {self.servis.servis_brand}")
        self.servis.company()

servis_company = servis("metoil")
person = Human("nicat", servis_company)
person.go_toservis()