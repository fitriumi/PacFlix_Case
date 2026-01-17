from existing_user import User
from new_user import NewUser



def main():
    print("=== Selamat datang di PacFlix ===")
    try:
        user_type = input("Apakah kamu user baru? (yes/no): ").lower()

        if user_type == "yes":
            username = input("Masukkan nama Anda: ")
            new_user = NewUser(username)

            update_plan = input("Apakah anda ingin update plan? (yes/no) ").lower()
            if update_plan == "yes":
                print(f"\n Pilih Plan:")
                print("1. Basic Plan")
                print("2. Standard Plan")
                print("3. Premium Plan")

                plan = int(input("Pilih plan yang Anda inginkan (1/2/3): "))
                if plan == 1:
                    new_plan = "Basic Plan"
                elif plan == 2:
                    new_plan = "Standard Plan"
                elif plan == 3:
                    new_plan = "Premium Plan"
                else:
                    raise Exception("Plan tidak tersedia")

                is_referral = input("Apakah kamu punya kode referral (yes/no)? ").lower()

                if is_referral == "yes":
                    code_referral = input("Masukkan kode referral anda:").lower()
                else:
                    code_referral = "invalid"

                result = new_user.pick_plan(new_plan, code_referral)
            
                print(f"Silakan lakukan pembayaran sebesar: {result}")
            
            else:
                print("Terima kasih telah berkunjung! Kami tunggu Anda bergabung!")

        else:
            username = input("Masukkan nama Anda: ")
            
            print(f"\n Pilih Plan:")
            print("1. Basic Plan")
            print("2. Standard Plan")
            print("3. Premium Plan")

            plan = int(input("Pilih plan Anda (1/2/3): "))
            if plan == 1:
                current_plan = "Basic Plan"
            elif plan == 2:
                current_plan = "Standard Plan"
            elif plan == 3:
                current_plan = "Premium Plan"
            else:
                raise Exception("Plan tidak tersedia")

            duration_plan = int(input("Berapa bulan anda berlangganan PacFlix? (contoh: 12) "))
            user = User(username, duration_plan, current_plan)
            
            while True:
                print(f"\n Pilih menu:")
                print("1. Cek benefit")
                print("2. Cek plan")
                print("3. Update plan")
                print("4. Keluar")

                menu_dipilih = int(input("Masukkan menu (1/2/3/4):"))

                if menu_dipilih == 1:
                    result = user.check_benefit()
                elif menu_dipilih == 2:
                    result = user.check_plan(username)
                elif menu_dipilih ==3:
                    new_plan = input("Anda ingin upgrade pada plan apa (Standard Plan/Premium Plan)? ")
                    result = user.upgrade_plan(username, current_plan, new_plan)
                    print(f"Terima kasih telah melakukan upgrade plan, silakan melakukan pembayaran sebesar: {result}")
                elif menu_dipilih ==4:
                    print("Terima kasih telah menggunakan PacFlix!")
                    break
                else:
                    raise Exception("Menu tidak tersedia")
    
    except Exception as e:
        print(e)
                    
main()