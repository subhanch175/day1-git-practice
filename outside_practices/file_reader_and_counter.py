import os
def get_valid_path():
  while True:
    get_path = input("Enter Your Folder Path: ")
    if not os.path.exists(get_path):
      print("Error Path Not Exist!")
      continue
    return get_path

def get_txt_file(get_path):
  files = os.listdir(get_path)
  txt_files = []
  total_files = 0
  for f in files:
    full_path = os.path.join(get_path, f)
    if os.path.isfile(full_path):
        total_files += 1
    
        if full_path.endswith(".txt"):
            txt_files.append(full_path)
    else:
        # print(f"{f} is not a text file")
        continue
  return txt_files, total_files

def process(txt_files):
    
    total_sum = 0
    total_read_files = 0
    for f in txt_files:
      
        try:
            with open (f, 'r') as file_1:
                data = file_1.read()
            numbers = int(data)
            total_sum += numbers
            total_read_files += 1
        except ValueError:
            print(f"Error: {f} Have Not Number!")
            continue
        
      
    return total_sum, total_read_files

def save_result(total_sum, total_read_files, total_files):
  with open("output.txt", 'w') as file1:
    file1.write(f"Total Sum Of Numbers {total_sum}\n")
    file1.write(f"Total Read Files {total_read_files}\n")
    file1.write(f"Total Files {total_files}\n")
    print("Result Saved In output.txt")

def main():
   get_path = get_valid_path()
   txt_files, total_files = get_txt_file(get_path)
   total_sum, total_read_files = process(txt_files)
   save_result(total_sum, total_read_files, total_files)

main()