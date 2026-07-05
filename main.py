# PERSONAL NOTES APP

def add_note():
  print("\n=== Add note ===\n")
  content = input("\nEnter your note: \n").strip()
  if not content:
    print("=== Note cannot be empty ===\n")
    return

  with open("notes.txt", 'a') as f:
    f.write(content + "\n")
  
  print("\n=== Note added successfully ===\n")

def view_note():
  print("\n=== View Note ===\n")
  try:
    with open("notes.txt", "r") as f:
      content = f.readlines()

      if not content:
        print("=== No note availabe ===\n")
        return
  
      for index, line in enumerate(content, start=1):
        print(f"{index}. {line}", end="")

  except FileNotFoundError:
    print("=== No file found ===\n")


def search_note():
  print("\n=== Search Note ===\n")
  # get valid keyword
  while True:
    keyword = input("Enter the keyword of the note you want to search for: ").strip().lower()
    
    if not keyword:
      print("=== Keyword can not be empty ===\n")
      continue

    break
  
  # read the file
  try:
    with open("notes.txt", "r") as f:
      content = f.readlines()

  except FileNotFoundError:
    print("=== File not found ===\n")
    return

  print("\n=== Matching notes ===\n")

  if not content:
    print("=== No notes available ===\n")
    return

  # Search for the keyword
  found = False

  for index, line in enumerate(content, start=1):
    if keyword in line.lower():
      print(f"{index}. {line}", end="")
      found = True

  if not found:
    print("=== No notes found ===\n")

    
def delete_note():
  print("\n=== Delete All Notes ===\n")
  while True:
    choice = input("Are you sure you want to delete all notes?(y/n): ").strip().lower()

    if choice == 'y':
      with open("notes.txt", "w") as f:
        pass
      print("=== All notes deleted successfully ===\n")
      break
    
    elif choice == 'n':
      print("=== Action cancelled ===\n")
      break

    else:
      print("=== Invalid input ===\n")
      continue


def show_menu():
  print("\n=== Menu ===\n")
  print("1. Add note")
  print("2. View note")
  print("3. Search note")
  print("4. Delete note")
  print("5. Exit")

def main():
  print("=== Welcome to Personal Notes App ===\n")
  while True:
    show_menu()
    try:
      choice = int(input("\nEnter you choice: "))
      
      if choice == 1:
        add_note()

      elif choice == 2:
        view_note()

      elif choice == 3:
        search_note()

      elif choice == 4:
        delete_note()
      
      elif choice == 5:
        print("\n=== Thank you for using our app ===\n")
        break
    
    except ValueError:
      print("--- Invalid input ---\n")

if __name__ == "__main__":
  main()
