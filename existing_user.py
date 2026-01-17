from tabulate import tabulate



class User:
    data = {
    "Shandy": ["Basic Plan", 12, "shandy-2134"],
    "Cahya": ["Standard Plan", 24, "cahya-abcd"],
    "Ana": ["Premium Plan", 5, "ana-2f9g"],
    "Bagus": ["Basic Plan", 11, "bagus-9f92"]
    }
    
    def __init__(self, username, duration_plan, current_plan):
        self.username = username
        self.duration_plan = duration_plan
        self.current_plan = current_plan

    def check_benefit(self):
        headers = ["Basic Plan", "Standard Plan",
                   "Premium Plan", "Services"
        ]
        
        tabel = [
            [True, True, True, "Bisa Stream"],
            [True, True, True, "Bisa Download"],
            [True, True, True, "Kualitas SD"],
            [False, True, True, "Kualitas HD"],
            [False, False, True, "Kualitas UHD"],
            [1, 2, 4, "Number of Devices"],
            ["3rd party only", "Basic Plan Content + Sports (F1, Football, Basketball)", "Basic Plan + Standard Plan + PacFlix Original Series or Movie", "Jenis Konten"],
            ["Rp 120.000,-", "Rp 160.000,-", "Rp 200.000,-", "Harga"]
        ]
        
        hasil = tabulate(tabel, headers)

        print("PacFlix Plan List")
        print(hasil)

    def check_plan(self, username):
        for key, value in self.data.items():
            if username == key:
                print(value[0])
                print(" ")
                print(value[1])
                print(" ")

                try:
                    if value[0] == "Basic Plan":
                        headers = ["Basic Plan", "Services"]
                        hasil = [
                        [True, "Bisa Stream"],
                        [True, "Bisa Download"],
                        [True, "Kualitas SD"],
                        [False, "Kualitas HD"],
                        [False, "Kualitas UHD"],
                        [1, "Number of Devices"],
                        ["3rd party only", "Jenis Konten"],
                        ["Rp 120.000,-", "Harga"]
                        ]

                        print(tabulate(hasil, headers))

                    elif value[0] == "Standard Plan":
                        headers = ["Standard Plan", "Services"]
                        hasil = [
                        [True, "Bisa Stream"],
                        [True, "Bisa Download"],
                        [True, "Kualitas SD"],
                        [True, "Kualitas HD"],
                        [False, "Kualitas UHD"],
                        [2, "Number of Devices"],
                        ["Basic Plan Content + Sports (F1, Football, Basketball)", "Jenis Konten"],
                        ["Rp 160.000,-", "Harga"]
                        ]

                        print(tabulate(hasil, headers))

                    elif value[0] == "Premium Plan":
                        headers = ["Premium Plan", "Services"]
                        hasil = [
                        [True, "Bisa Stream"],
                        [True, "Bisa Download"],
                        [True, "Kualitas SD"],
                        [True, "Kualitas HD"],
                        [True, "Kualitas UHD"],
                        [4, "Number of Devices"],
                        ["Basic Plan + Standard Plan + PacFlix Original Series or Movie", "Jenis Konten"],
                        ["Rp 200.000,-", "Harga"]
                        ]

                        print(tabulate(hasil, headers))
                        
                    else:
                        raise ValueError("Plan tidak tersedia")
                except ValueError as e:
                    print(f"Terjadi error: {e}")
                    
    def upgrade_plan(self, username, current_plan, new_plan):
        try:
            
            for key, value in self.data.items():
                if username==key and current_plan==value[0] and current_plan!=new_plan:
                    if new_plan == "Standard Plan" and current_plan == "Basic Plan":
                        if self.duration_plan > 12:
                            price = 160_000 - (0.05*160_000)
                        else:
                            price = 160_000
                        return price

                    elif new_plan == "Premium Plan":
                        if self.duration_plan > 12:
                            price = 200_000 - (0.05*200_000)
                        else:
                            price = 200_000
                        return price

                    elif new_plan=="Basic Plan" or (new_plan=="Standard Plan" and current_plan=="Premium Plan") :
                        raise ValueError("Mohon maaf, anda tidak dapat downgrade plan")
                    
                    else:
                        raise ValueError("Plan tidak tersedia")

            raise ValueError("Masukkan data yang benar! Data tidak sesuai")
        
        except ValueError as e:
            print(e)