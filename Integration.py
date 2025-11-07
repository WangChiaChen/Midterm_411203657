# initial environment
# import modules
import tkinter as tk
import sqlite3
from tkinter import messagebox

# basic GUI 
root = tk.Tk()
root.title('INTEGRATION')
root.geometry('300x400')  # ✅ 已修改為 300x400

# student ID label and entry
label_id = tk.Label(root, text='Student ID')
label_id.pack(pady=(15,5))
entry_id = tk.Entry(root, width=25)
entry_id.pack()

# student name label and entry
label_name = tk.Label(root, text='Student Name')
label_name.pack(pady=(10,5))
entry_name = tk.Entry(root, width=25)
entry_name.pack()

# setting print_student function
def print_student():
    student_id = entry_id.get()
    student_name = entry_name.get()

    print('Student ID: {}'.format(student_id))
    print('Student Name: {}'.format(student_name))
    print('-' * 30)

# new a button: Print
botton_print = tk.Button(root, text='Print', command=print_student)
botton_print.pack(pady=15)

# connect to database and build environment
conn = sqlite3.connect('Student.db')
cursor = conn.cursor()

# def a create_student()
def create_student():
    student_id = entry_id.get()
    student_name = entry_name.get().lower()  # application layer

    cursor.execute('INSERT INTO DB_student (db_student_id, db_student_name) VALUES (?, ?)', 
                   (student_id, student_name))
    conn.commit()

    print('Student ID: {}'.format(student_id))
    print('Student Name: {}'.format(student_name))
    print('-' * 30)

button_create = tk.Button(root, text='Create', command=create_student)
button_create.pack(pady=20)

# def a overview_student()
def overview_student():
    cursor.execute('SELECT * FROM DB_student')
    overview = cursor.fetchall()
    print(overview)

# new button: Overview
botton_overview = tk.Button(root, text='Overview', command=overview_student)
botton_overview.pack(pady=10)

# ✅ 新增 delete_student() 函式
def delete_student():
    student_id = entry_id.get()
    if not student_id:
        messagebox.showwarning('警告', '請輸入要刪除的學生 ID')
        return

    cursor.execute('SELECT * FROM DB_student WHERE db_student_id = ?', (student_id,))
    record = cursor.fetchone()

    if record:
        cursor.execute('DELETE FROM DB_student WHERE db_student_id = ?', (student_id,))
        conn.commit()
        messagebox.showinfo('成功', f'已刪除學號 {student_id} 的資料')
    else:
        messagebox.showwarning('找不到資料', f'找不到學號 {student_id} 的資料')

# ✅ 新增刪除按鈕
button_delete = tk.Button(root, text='Delete', command=delete_student, bg='tomato', fg='white')
button_delete.pack(pady=15)

root.mainloop()  # must be put to the end of programming code
