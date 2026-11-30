'''
모듈명: health_gui.py
작성일: 2026.11.30
작성자: 조영채
주 담당 영역: GUI 시각화 및 이벤트 연동


세부 요구사항 내용: 
    - 화면 레이아웃 구성: 입력 폼(Entry), 버튼, 파일 형식 선택 위젯 등을 갖춘 윈도우 인터페이스 제공
    - 표 시각화 (Treeview): 등록된 건강 정보를 엑셀 표 격자 형태로 출력하고 스크롤바 연동
    - 이벤트 바인딩: 표의 행 클릭 시 입력창에 데이터가 자동 입력(<<TreeviewSelect>>)되도록 연동
    - 로직 호출 및 피드백: 사용자 액션을 모듈 2(로직)로 전달하고, 성공/실패 여부를 messagebox로 안내


** AI 사용한 코드 **
    - AI 종류: ChatGPT (GPT-6)
    - AI 사용 목적: GUI를 구현하는 데 있어 익히지 못했거나 생소한 문법들을
      이용한 기능을 사용해 완성도를 높이기 위함
    - 사용한 사람: 조영채
    - 사용 날짜: 2026.11.30
'''

from tkinter import *
from health_logic import HealthLogic
from tkinter import messagebox

logic = HealthLogic()
window = Tk()
window.title("건강 정보 관리 프로그램")
window.geometry("700x500")
window.resizable(False, False)


# 프레임 생성
main_frame = Frame(window)
add_frame = Frame(window)
list_frame = Frame(window)
search_frame = Frame(window)
edit_frame = Frame(window)
delete_frame = Frame(window)


# 화면 전환 함수
def change_frame(frame):
    main_frame.pack_forget()
    add_frame.pack_forget()
    list_frame.pack_forget()
    search_frame.pack_forget()
    edit_frame.pack_forget()
    delete_frame.pack_forget()

    frame.pack(fill="both", expand=True)

def go_main():
    change_frame(main_frame)

def open_add():
    change_frame(add_frame)

def open_list():
    change_frame(list_frame)
    refresh_list()

def open_search():
    change_frame(search_frame)

def open_edit():
    change_frame(edit_frame)

def open_delete():
    change_frame(delete_frame)


# 건강 정보 저장 함수
def save_record():
    name = name_entry.get().strip()
    birth = birth_entry.get().strip()
    gender = gender_var.get()
    height = height_entry.get().strip()
    weight = weight_entry.get().strip()

    if not name or not birth or not gender or not height or not weight:
        messagebox.showwarning("입력 오류", "모든 정보를 입력하세요.")
        return

    result = logic.add_record(name, birth, gender, height, weight)

    if result:
        messagebox.showinfo("저장 완료", "건강 정보가 저장되었습니다.")

        name_entry.delete(0, END)
        birth_entry.delete(0, END)
        gender_var.set("")
        height_entry.delete(0, END)
        weight_entry.delete(0, END)

    else:
        messagebox.showerror("저장 실패", "입력값을 확인하세요.\n중복 정보이거나 잘못된 입력입니다.")


# 이름 및 ID 검색 함수
def search_data():
    keyword = search_entry.get().strip()

    if not keyword:
        messagebox.showwarning("검색 오류", "이름 또는 ID를 입력하세요.")
        return

    search_result_list.delete(0, END)
    results = logic.search_records(keyword)

    if not results:
        search_result_list.insert(END, "검색 결과가 없습니다.")
        return

    for record in results:
        search_result_list.insert(
            END,
            f"ID: {record.id} | 이름: {record.name} | 생년: {record.birth} | "
            f"성별: {record.gender} | 키: {record.height} | 몸무게: {record.weight} | "
            f"BMI: {record.bmi} | 상태: {record.status}"
        )


# 수정할 건강 정보 불러오기
def load_edit_record():
    record_id = edit_id_entry.get().strip()

    if not record_id:
        messagebox.showwarning("입력 오류", "수정할 ID를 입력하세요.")
        return

    record = logic.get_record(record_id)

    if record is None:
        messagebox.showerror("검색 실패", "해당 ID의 정보가 없습니다.")
        return

    # 이름, 생년, 성별 표시
    edit_name_entry.config(state="normal")
    edit_name_entry.delete(0, END)
    edit_name_entry.insert(0, record.name)
    edit_name_entry.config(state="disabled")

    edit_birth_entry.config(state="normal")
    edit_birth_entry.delete(0, END)
    edit_birth_entry.insert(0, record.birth)
    edit_birth_entry.config(state="disabled")

    edit_gender_var.set(record.gender)

    # 키와 몸무게 입력
    edit_height_entry.delete(0, END)
    edit_height_entry.insert(0, record.height)

    edit_weight_entry.delete(0, END)
    edit_weight_entry.insert(0, record.weight)


# 건강 정보 수정 저장
def save_edit_record():
    record_id = edit_id_entry.get().strip()
    height = edit_height_entry.get().strip()
    weight = edit_weight_entry.get().strip()

    if not record_id or not height or not weight:
        messagebox.showwarning("입력 오류", "ID, 키, 몸무게를 입력하세요.")
        return

    result = logic.update_records(record_id, height, weight)

    if result:
        messagebox.showinfo("수정 완료", "건강 정보가 수정되었습니다.")
        refresh_list()

        edit_id_entry.delete(0, END)
        edit_name_entry.config(state="normal")
        edit_name_entry.delete(0, END)
        edit_name_entry.config(state="disabled")
        edit_birth_entry.config(state="normal")
        edit_birth_entry.delete(0, END)
        edit_birth_entry.config(state="disabled")
        edit_gender_var.set("")
        edit_height_entry.delete(0, END)
        edit_weight_entry.delete(0, END)

    else:
        messagebox.showerror("수정 실패", "ID 또는 키, 몸무게를 확인하세요.")


# 건강 정보 삭제
def delete_data():
    record_id = delete_id_entry.get().strip()

    if not record_id:
        messagebox.showwarning("입력 오류", "삭제할 ID를 입력하세요.")
        return

    record = logic.get_record(record_id)

    if record is None:
        messagebox.showerror("검색 실패", "해당 ID의 정보가 없습니다.")
        return

    confirm = messagebox.askyesno(
        "삭제 확인",
        f"이름: {record.name}\nID: {record.id}\n\n정말 삭제하시겠습니까?")

    if confirm:
        result = logic.delete_record(record_id)

        if result:
            messagebox.showinfo("삭제 완료", "건강 정보가 삭제되었습니다.")
            delete_id_entry.delete(0, END)
            refresh_list()
        else:
            messagebox.showerror("삭제 실패", "정보 삭제에 실패했습니다.")


# 전체 건강 정보 목록 갱신
def refresh_list():
    record_list.delete(0, END)
    records = logic.get_all_records()

    for record in records:
        record_list.insert(
            END,
            f"ID: {record.id} | 이름: {record.name} | 생년: {record.birth} | "
            f"성별: {record.gender} | 키: {record.height} | 몸무게: {record.weight} | "
            f"BMI: {record.bmi} | 상태: {record.status}"
        )

    refresh_statistics()


# 건강 정보 통계 갱신
def refresh_statistics():
    records = logic.get_all_records()

    if not records:
        statistics_label.config(text="등록된 건강 정보가 없습니다.")
        return

    result = logic.get_statistics()

    if result:
        weight_avg, height_avg, bmi_avg = result

        statistics_label.config(
            text=f"전체 등록 인원: {len(records)}명\n평균 몸무게: {weight_avg}\n"
                 f"평균 키: {height_avg}\n평균 BMI: {bmi_avg}")


# 메인 화면
title = Label(main_frame, text="건강 정보 관리 프로그램", font=("맑은 고딕", 16))
title.grid(row=0, column=0, columnspan=2, pady=20)

add_record_button = Button(main_frame, text="건강 정보 추가하기",
                           bg="white", fg="black",
    width=30, height=5, command=open_add)

entire_record_button = Button(main_frame, text="전체 건강 정보 확인하기",
                              bg="white", fg="black", width=30, height=5, command=open_list)

search_record_button = Button(main_frame, text="이름 및 ID로 검색하기",
                              bg="white", fg="black", width=30, height=5, command=open_search)

edit_record_button = Button(main_frame, text="정보 수정하기", bg="white", fg="black",
    width=30, height=5, command=open_edit)

delete_record_button = Button(main_frame, text="건강 정보 삭제하기", bg="white", fg="black",
    width=30, height=5, command=open_delete)

add_record_button.grid(row=1, column=0, padx=8, pady=5)
entire_record_button.grid(row=1, column=1, padx=8, pady=5)
search_record_button.grid(row=2, column=0, padx=8, pady=5)
edit_record_button.grid(row=2, column=1, padx=8, pady=5)
delete_record_button.grid(row=3, column=0, columnspan=2, padx=8, pady=5)


# 건강 정보 추가 화면
add_label = Label(add_frame, text="신규 정보를 입력하세요.")
add_label.grid(row=0, column=0, columnspan=2, pady=20)

Label(add_frame, text="이름").grid(row=1, column=0, padx=10, pady=5)
name_entry = Entry(add_frame)
name_entry.grid(row=1, column=1, padx=10, pady=5)

Label(add_frame, text="생년").grid(row=2, column=0, padx=10, pady=5)
birth_entry = Entry(add_frame)
birth_entry.grid(row=2, column=1, padx=10, pady=5)

Label(add_frame, text="성별").grid(row=3, column=0, padx=10, pady=5)
gender_var = StringVar()

male_button = Radiobutton(add_frame, text="남성", variable=gender_var, value="남성")
male_button.grid(row=3, column=1, sticky="w")

female_button = Radiobutton(add_frame, text="여성", variable=gender_var, value="여성")
female_button.grid(row=3, column=1, sticky="e")

Label(add_frame, text="키(cm)").grid(row=4, column=0, padx=10, pady=5)
height_entry = Entry(add_frame)
height_entry.grid(row=4, column=1, padx=10, pady=5)

Label(add_frame, text="몸무게(kg)").grid(row=5, column=0, padx=10, pady=5)
weight_entry = Entry(add_frame)
weight_entry.grid(row=5, column=1, padx=10, pady=5)

Button(add_frame, text="저장하기",
       command=save_record).grid(row=6, column=0, padx=10, pady=20)
Button(add_frame, text="메인 화면으로 돌아가기",
       command=go_main).grid(row=6, column=1, padx=10, pady=20)


# 전체 건강 정보 확인 화면
Label(list_frame, text="전체 건강 정보 조회").pack(pady=15)

record_list = Listbox(list_frame, width=90, height=12)
record_list.pack(padx=10, pady=5)

scrollbar = Scrollbar(list_frame)
scrollbar.pack(side="right", fill="y")

record_list.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=record_list.yview)

Button(list_frame, text="새로고침", command=refresh_list).pack(pady=5)

statistics_label = Label(list_frame, text="")
statistics_label.pack(pady=10)

Button(list_frame, text="메인 화면으로 돌아가기", command=go_main).pack(pady=5)


# 이름 및 ID 검색 화면
Label(search_frame, text="이름 및 ID로 검색").pack(pady=10)

search_entry = Entry(search_frame, width=35)
search_entry.pack(pady=5)

# 검색 버튼
search_button = Button(search_frame, text="검색하기", command=search_data)
search_button.pack(pady=5)

# 검색 결과 영역
search_result_frame = Frame(search_frame)
search_result_frame.pack(padx=10, pady=5, fill="both", expand=True)

search_result_list = Listbox(search_result_frame, width=70, height=12)
search_result_list.pack(side="left", fill="both", expand=True)

# 세로 스크롤바
search_scrollbar = Scrollbar(search_result_frame, orient="vertical")
search_scrollbar.pack(side="right", fill="y")

search_result_list.config(yscrollcommand=search_scrollbar.set)
search_scrollbar.config(command=search_result_list.yview)

# 가로 스크롤바
search_horizontal = Scrollbar(search_frame, orient="horizontal")
search_horizontal.pack(fill="x", padx=10)

search_result_list.config(xscrollcommand=search_horizontal.set)
search_horizontal.config(command=search_result_list.xview)

# 뒤로가기 버튼
back_search = Button(search_frame, text="메인 화면으로 돌아가기", command=go_main)
back_search.pack(pady=5)


# 정보 수정 화면
Label(edit_frame, text="건강 정보 수정").grid(row=0, column=0, columnspan=2, pady=20)

Label(edit_frame, text="수정할 ID").grid(row=1, column=0, padx=10, pady=5)
edit_id_entry = Entry(edit_frame)
edit_id_entry.grid(row=1, column=1, padx=10, pady=5)

Button(edit_frame, text="정보 불러오기",
       command=load_edit_record).grid(row=2, column=0, columnspan=2, pady=10)

Label(edit_frame, text="이름").grid(row=3, column=0, padx=10, pady=5)
edit_name_entry = Entry(edit_frame, state="disabled")
edit_name_entry.grid(row=3, column=1, padx=10, pady=5)

Label(edit_frame, text="생년").grid(row=4, column=0, padx=10, pady=5)
edit_birth_entry = Entry(edit_frame, state="disabled")
edit_birth_entry.grid(row=4, column=1, padx=10, pady=5)

Label(edit_frame, text="성별").grid(row=5, column=0, padx=10, pady=5)
edit_gender_var = StringVar()

Radiobutton(edit_frame, text="남성", variable=edit_gender_var, value="남성",
            state="disabled").grid(row=5, column=1, sticky="w")
Radiobutton(edit_frame, text="여성", variable=edit_gender_var, value="여성",
            state="disabled").grid(row=5, column=1, sticky="e")

Label(edit_frame, text="키(cm)").grid(row=6, column=0, padx=10, pady=5)
edit_height_entry = Entry(edit_frame)
edit_height_entry.grid(row=6, column=1, padx=10, pady=5)

Label(edit_frame, text="몸무게(kg)").grid(row=7, column=0, padx=10, pady=5)
edit_weight_entry = Entry(edit_frame)
edit_weight_entry.grid(row=7, column=1, padx=10, pady=5)

Button(edit_frame, text="수정 저장",
       command=save_edit_record).grid(row=8, column=0, padx=10, pady=5)
Button(edit_frame, text="메인 화면으로 돌아가기",
       command=go_main).grid(row=8, column=1, padx=10, pady=5)


# 건강 정보 삭제 화면
Label(delete_frame, text="건강 정보 삭제").grid(row=0, column=0, columnspan=2, pady=25)
Label(delete_frame, text="삭제할 ID").grid(row=1, column=0, padx=10, pady=10)

delete_id_entry = Entry(delete_frame)
delete_id_entry.grid(row=1, column=1, padx=10, pady=10)

Button(delete_frame, text="삭제하기",
       command=delete_data).grid(row=2, column=0, columnspan=2, pady=15)
Button(delete_frame, text="메인 화면으로 돌아가기",
       command=go_main).grid(row=3, column=0, columnspan=2, pady=10)


# 프로그램 실행
main_frame.pack(fill="both", expand=True)
window.mainloop()
