
# case 1 : Hiển thị 
def seen_student(students_list) :
  if not students_list :
    print(" CHƯA TỒN TẠI SINH VIÊN TRONG HỆ THỐNG ")
    return
  
  print("\n---- DANH SÁCH ĐIỂM SINH VIÊN ----")
  for value in students_list :
    student_id , name , math , physics , chemistry , avg , evaluate = value.values()
    print(f"Mã: {student_id} | Tên: {name} | Điểm toán: {math} | Điểm lý: {physics} | Điểm hóa: {chemistry} | ĐTB: {avg} | Xếp loại: {evaluate}".format_map(value))

# Tìm id sinh viên
def find_id_students(id , students_list):
  index = next((index for index , value in enumerate(students_list) if id == value['student_id']) , -1)
  return index 

# Xếp loại học lực
def academic_ranking (avg) :
  if avg >= 8 :
    return "Giỏi"
  elif avg >= 7 :
    return "Khá"
  elif avg >=5 :
    return "Trung bình"
  else :
    return "Yếu"

# case 2 : add student
def add_student(students_list) :
  while True :
    new_id = input("Nhập mã id của sinh viên mới: ").strip().upper()
    if not new_id :
      print("Không được để trống !!")
      continue
    break
  index = find_id_students(new_id , students_list)
  if index != -1 :
    print("  -> Mã sinh viên đã tồn tại !!")
    return
  
  while True :
    new_name = input("Nhập tên của sinh viên mới: ").strip().title()
    if not new_name :
      print("Không đc để trống")
      continue
    break
  
  while True :
    new_math = input(f"Nhập điểm toán của sinh viên {new_id}: ").strip()
    if not new_math :
      print("Không được để trống")
      continue
    try :
      new_math = float(new_math)
    except ValueError :
      print("Vui lòng nhập đúng định dạng số !!")
      continue
    if new_math < 0 or new_math >10 :
      print("Vui lòng nhập điểm trong khoảng từ 0 đến 10 ")
      continue
    break
  
  while True :
    new_physics = input(f"Nhập điểm lý của sinh viên {new_id}: ").strip()
    if not new_physics :
      print("Không được để trống")
      continue
    try :
      new_physics = float(new_physics)
    except ValueError :
      print("Vui lòng nhập đúng định dạng số !!")
      continue
    if new_physics < 0 or new_physics >10 :
      print("Vui lòng nhập điểm trong khoảng từ 0 đến 10 ")
      continue
    break
  
  while True :
    new_chemistry = input(f"Nhập điểm hóa của sinh viên {new_id}: ").strip()
    if not new_chemistry :
      print("Không được để trống")
      continue
    try :
      new_chemistry = float(new_chemistry)
    except ValueError :
      print("Vui lòng nhập đúng định dạng số !!")
      continue
    if new_chemistry < 0 or new_chemistry >10 :
      print("Vui lòng nhập điểm trong khoảng từ 0 đến 10 ")
      continue
    break
  
  avg = (new_math + new_physics + new_chemistry) / 3
  rank =  academic_ranking(avg)
  students_list.append(
      {
        "student_id" : new_id ,
        "name" : new_name,
        "math" : new_math,
        "physics" : new_physics,
        "chemistry" : new_chemistry,
        "avg" : avg,
        "evaluate" : rank
      } ) 
  
  print(f"Đã thêm thành công sinh viên: {new_id}")
  
# case 3 : Cập nhật kết quả học tập 
def update_student(students_list) :
  while True :
    new_id = input("Nhập mã id của sinh viên cần cập nhật: ").strip().upper()
    if not new_id :
      print("Không được để trống !!")
      continue
    break
  index = find_id_students(new_id , students_list)
  if index == -1 :
    print("  -> Mã sinh viên không tồn tại trong hệ thống !!")
    return
  
    
  while True :
    new_math = input(f"Nhập điểm toán của sinh viên {new_id}: ").strip()
    if not new_math :
      print("Không được để trống")
      continue
    try :
      new_math = float(new_math)
    except ValueError :
      print("Vui lòng nhập đúng định dạng số !!")
      continue
    if new_math < 0 or new_math >10 :
      print("Vui lòng nhập điểm trong khoảng từ 0 đến 10 ")
      continue
    break
  
  while True :
    new_physics = input(f"Nhập điểm lý của sinh viên {new_id}: ").strip()
    if not new_physics :
      print("Không được để trống")
      continue
    try :
      new_physics = float(new_physics)
    except ValueError :
      print("Vui lòng nhập đúng định dạng số !!")
      continue
    if new_physics < 0 or new_physics >10 :
      print("Vui lòng nhập điểm trong khoảng từ 0 đến 10 ")
      continue
    break
  
  while True :
    new_chemistry = input(f"Nhập điểm hóa của sinh viên {new_id}: ").strip()
    if not new_chemistry :
      print("Không được để trống")
      continue
    try :
      new_chemistry = float(new_chemistry)
    except ValueError :
      print("Vui lòng nhập đúng định dạng số !!")
      continue
    if new_chemistry < 0 or new_chemistry >10 :
      print("Vui lòng nhập điểm trong khoảng từ 0 đến 10 ")
      continue
    break
  
  avg = (new_math + new_physics + new_chemistry) / 3
  rank =  academic_ranking(avg)
  students_list[index].update(
    {
      "math" : new_math,
      "physics" : new_physics,
      "chemistry" : new_chemistry,
      "avg" : avg,
      "evaluate" : rank
    }
  )
  
  print(f"Cập nhật điểm của sinh viên {new_id} thành công")

# case 4 : Xóa sinh viên 
def delete_student(students_list) :
  while True :
    new_id = input("Nhập mã id của sinh viên cần xóa: ").strip().upper()
    if not new_id :
      print("Không được để trống !!")
      continue
    break
  index = find_id_students(new_id , students_list)
  if index == -1 :
    print("  -> Mã sinh viên không tồn tại trong hệ thống !!")
    return
  
  students_list.pop(index)
  print(f"Đã xóa thành công {new_id}")
  
# case 5 : Tìm kiếm sinh viên 
def find_student (students_list) :
  
  while True :
    new_id = input("Nhập mã id hoặc tên của sinh viên cần tìm kiếm: ").strip().upper()
    if not new_id :
      print("Không được để trống !!")
      continue
    break
  
  index = find_id_students(new_id , students_list)
  
  check_id_exists = False
  
  if index == -1 :
    check_id_exists = False
  else :
    check_id_exists = True
    value_search = students_list[index] 
    print('Mã: {student_id} | Tên : {name} | Điểm toán: {math} | Điểm lý :{physics} | Điểm hóa :{chemistry} | Điểm trung bình: {avg} | Xếp loại: {evaluate}'.format_map(value_search))
      
    return
    
  if check_id_exists == False :
    for value in students_list :
  
      if new_id in value['name'].upper() :
        value_search = value 
        print('Mã: {student_id} | Tên : {name} | Điểm toán: {math} | Điểm lý :{physics} | Điểm hóa :{chemistry} | Điểm trung bình: {avg} | Xếp loại: {evaluate}'.format_map(value_search))
        check_id_exists = True
    return   
    
  if check_id_exists == False :
    print("Không tìm thấy sinh viên !!")
  
# case 6 : Thống kê điểm trung bình
def avg_score(students_list) :
  if not students_list :
    print("Danh sách điểm sinh viên đang trống")
    return
  
  good = sum([1 for value in students_list if value['evaluate'] == 'Giỏi' ])
  rather = sum([1 for value in students_list if value['evaluate'] == 'Khá' ])
  medium = sum([1 for value in students_list if value['evaluate'] == 'Trung bình' ])
  weak = sum([1 for value in students_list if value['evaluate'] == 'Yếu'])
  print('\n---- THỐNG KÊ ĐIỂM TRUNG BÌNH ----')
  print(f"Giỏi: {good} | Khá: {rather} | Trung bình: {medium} |Yếu: {weak}")
  

def main() :
  
  students_list = [
    {
      "student_id" : "SV001" ,
      "name" : "Tran Ngoc Phuong Anh",
      "math" : 8.5,
      "physics" : 7.0,
      "chemistry" : 9.0,
      "avg" : 8.17,
      "evaluate" : "Giỏi"
    } ,
    {
      "student_id" : "SV002" ,
      "name" : "Vu Xuan Bach" ,
      "math" : 8.5 ,
      "physics" : 7.0 ,
      "chemistry" : 9.0 ,
      "avg" : 8.17 ,
      "evaluate" : "Giỏi"
    } 
  ]
  
  while True :
    choice = input("""\n----  QUẢN LÝ KẾT QUẢ SINH VIÊN ----
  1. Hiển thị danh sách sinh viên
  2. Tiếp nhận sinh viên
  3. Cập nhật kết quả học tập
  4. Xoá sinh viên
  5. Tìm kiếm sinh viên
  6. Thống kê điểm TB
  7. Thoát
-------------------------------------------
Nhập lựa chọn của bạn (1-8):_""")
    if choice == '' :
      print("Không được để trống !!")
      continue
    
    match choice :
      case "1" :
        seen_student(students_list)
      case "2" :
        add_student(students_list) 
      case "3" :
        update_student(students_list)
      case "4" :
        delete_student(students_list)
      case "5" :
        find_student (students_list)
      case "6" :
        avg_score(students_list)
      case "7" :
        print('Cảm ơn vì đã đến !!!')
        break
      case _ :
        print("Lựa chọn không hợp lệ vui lòng chọn từ 1 đến 8")
        continue
      
      
main()