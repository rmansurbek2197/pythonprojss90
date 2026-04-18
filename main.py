class BackupSystem:
    def __init__(self):
        self.files = {}
        self.backups = {}

    def add_file(self, filename, content):
        self.files[filename] = content
        self.backups[filename] = [content]

    def update_file(self, filename, new_content):
        if filename in self.files:
            self.backups[filename].append(new_content)
            self.files[filename] = new_content
        else:
            self.add_file(filename, new_content)

    def get_file(self, filename):
        return self.files.get(filename)

    def get_backup(self, filename, version):
        if filename in self.backups:
            if version <= len(self.backups[filename]):
                return self.backups[filename][version - 1]
            else:
                return None
        else:
            return None

    def delete_file(self, filename):
        if filename in self.files:
            del self.files[filename]
            del self.backups[filename]

    def list_files(self):
        return list(self.files.keys())

    def list_backups(self, filename):
        if filename in self.backups:
            return self.backups[filename]
        else:
            return None


def main():
    backup_system = BackupSystem()
    while True:
        print("1. Fayl qo'shish")
        print("2. Fayl yangilash")
        print("3. Fayl olish")
        print("4. Faylning nusxasini olish")
        print("5. Fayl o'chirish")
        print("6. Fayllar ro'yxatini ko'rish")
        print("7. Faylning nusxalari ro'yxatini ko'rish")
        print("8. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            filename = input("Fayl nomi: ")
            content = input("Fayl mazmuni: ")
            backup_system.add_file(filename, content)
        elif choice == "2":
            filename = input("Fayl nomi: ")
            new_content = input("Yangi fayl mazmuni: ")
            backup_system.update_file(filename, new_content)
        elif choice == "3":
            filename = input("Fayl nomi: ")
            print(backup_system.get_file(filename))
        elif choice == "4":
            filename = input("Fayl nomi: ")
            version = int(input("Nusxa versiyasi: "))
            print(backup_system.get_backup(filename, version))
        elif choice == "5":
            filename = input("Fayl nomi: ")
            backup_system.delete_file(filename)
        elif choice == "6":
            print(backup_system.list_files())
        elif choice == "7":
            filename = input("Fayl nomi: ")
            print(backup_system.list_backups(filename))
        elif choice == "8":
            break
        else:
            print("Noto'g'ri tanlov")

if __name__ == "__main__":
    main()