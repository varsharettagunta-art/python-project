from backup import create_backup, list_backups, restore_backup

while True:
    print("\nELECTRICITY BOARD BACKUP SYSTEM")
    print("1. Create Backup")
    print("2. List Backups")
    print("3. Restore Backup")
    print("4. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        create_backup()
    elif ch == '2':
        list_backups()
    elif ch == '3':
        list_backups()
        name = input("Enter backup name: ")
        confirm = input("Restore? (yes/no): ")
        if confirm.lower() == 'yes':
            restore_backup(name)
        else:
            print("Restore cancelled")
    elif ch == '4':
        print("Thank you!")
        break
    else:
        print("Invalid choice")