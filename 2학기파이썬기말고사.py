# Python 3.10 이상 / VS Code에서 실행 / tkinter는 파이썬에 기본 포함 (pip 설치 불필요)  # [전역] 실행환경·내장모듈 안내
import tkinter as tk  # [전역] GUI 창·위젯용 tkinter 호출
from tkinter import messagebox  # [전역] 알림·경고 팝업창용 모듈 호출
# [전역] 영역 구분용 빈 줄
MAX_TASKS = 10  # [전역] 할 일 최대 개수 상수(10개)
MAX_LENGTH = 20  # [전역] 항목 최대 글자수 상수(20자)
tasks = []  # [전역] 할 일 목록 저장 리스트
done = []  # [전역] 완료 여부(T/F) 저장 리스트
# [전역] 변수와 함수 구분 빈 줄
def clean_text(text):  # [전역] 앞뒤 공백 제거 함수 정의
    return text.strip()  # [clean_text] 공백 제거 후 문자열 반환
# [전역] 함수 구분용 빈 줄
def add_task():  # [전역] 할 일 검증 및 추가 함수
    text = clean_text(entry.get())  # [add_task] 입력값 읽고 공백 제거
    if text == "":  # [add_task] 빈 문자열 여부 검사
        messagebox.showwarning("경고", "할 일을 입력하세요.")  # [add_task] 미입력 경고창 띄움
        return  # [add_task] 빈 입력 시 조기 종료
    if len(text) > MAX_LENGTH:  # [add_task] 20자 초과 여부 검사
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.")  # [add_task] 글자수 초과 안내창 표시
        return  # [add_task] 글자수 초과 시 조기 종료
    if len(tasks) >= MAX_TASKS:  # [add_task] 최대 개수(10개) 도달 확인
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.")  # [add_task] 최대 개수 초과 안내창 표시
        return  # [add_task] 개수 초과 시 조기 종료
    if text in tasks:  # [add_task] 기존 목록 중복 여부 확인
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")  # [add_task] 중복 항목 안내창 표시
        return  # [add_task] 중복일 때 조기 종료
    tasks.append(text)  # [add_task] 유효 할 일을 목록 끝에 추가
    done.append(False)  # [add_task] 초기 완료상태(False) 추가
    entry.delete(0, tk.END)  # [add_task] 연속 입력 위해 입력창 초기화
    refresh_list()  # [add_task] 화면 목록·상태 즉시 갱신
# [전역] 함수 구분용 빈 줄
def toggle_done():  # [전역] 완료/미완료 전환 함수 정의
    selected = listbox.curselection()  # [toggle_done] 현재 선택 항목 위치 조회
    if not selected:  # [toggle_done] 미선택 여부 확인
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.")  # [toggle_done] 항목 선택 유도 경고창
        return  # [toggle_done] 미선택 시 오류 방지 종료
    index = selected[0]  # [toggle_done] 선택된 첫 인덱스 추출
    done[index] = not done[index]  # [toggle_done] 완료 상태 반전(T↔F)
    refresh_list()  # [toggle_done] 변경된 상태 화면 반영
# [전역] 함수 구분용 빈 줄
def delete_task():  # [전역] 선택 항목 1개 삭제 함수
    selected = listbox.curselection()  # [delete_task] 선택된 항목 위치 조회
    if not selected:  # [delete_task] 미선택 여부 확인
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.")  # [delete_task] 삭제 대상 선택 경고창
        return  # [delete_task] 미선택 시 조기 종료
    index = selected[0]  # [delete_task] 삭제할 항목 인덱스 추출
    del tasks[index]  # [delete_task] 할 일 리스트에서 항목 삭제
    del done[index]  # [delete_task] 인덱스 맞춤용 상태 삭제
    refresh_list()  # [delete_task] 삭제 후 화면 목록 갱신
# [전역] 함수 구분용 빈 줄
def clear_done():  # [전역] 완료 항목 일괄 삭제 함수
    i = len(tasks) - 1  # [clear_done] 뒤에서부터 순회할 끝 인덱스
    while i >= 0:  # [clear_done] 인덱스 밀림 방지 역순 반복
        if done[i]:  # [clear_done] 해당 항목 완료 여부 확인
            del tasks[i]  # [clear_done] 완료된 할 일 항목 삭제
            del done[i]  # [clear_done] 완료된 상태 값 함께 삭제
        i -= 1  # [clear_done] 앞쪽 항목으로 인덱스 감소
    refresh_list()  # [clear_done] 정리 후 화면 목록 갱신
# [전역] 함수 구분용 빈 줄
def count_done():  # [전역] 완료 개수 집계 함수 정의
    return done.count(True)  # [count_done] True 개수 세어 반환
# [전역] 함수 구분용 빈 줄
def count_pending():  # [전역] 미완료 개수 계산 함수 정의
    return len(tasks) - count_done()  # [count_pending] 전체 빼기 완료 개수 반환
# [전역] 함수 구분용 빈 줄
def refresh_list():  # [전역] 목록·상태바 화면 갱신 함수
    listbox.delete(0, tk.END)  # [refresh_list] 기존 리스트박스 내용 비움
    done_count = count_done()  # [refresh_list] 완료 개수 미리 계산
    for i, task in enumerate(tasks):  # [refresh_list] 번호·할 일 함께 순회
        mark = "[v]" if done[i] else "[]"  # [refresh_list] 완료 [v] / 미완료 [] 기호
        listbox.insert(tk.END, f"{mark} {task}")  # [refresh_list] 기호+할 일 리스트에 삽입
    rate = done_count / len(tasks) * 100 if tasks else 0  # [refresh_list] 0나누기 방지 후 달성률(%) 계산
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")  # [refresh_list] 전체·완료·미완료·달성률 출력
# [전역] 함수부와 GUI 구성부 구분
root = tk.Tk()  # [전역] 메인 윈도우 창 객체 생성
root.title("할 일 관리 프로그램")  # [전역] 창 상단 제목 설정
root.geometry("380x440")  # [전역] 초기 창 크기(380x440) 지정
# [전역] 위젯 배치 구분용 빈 줄
title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold"))  # [전역] 상단 제목 라벨 위젯 생성
title_label.pack(pady=8)  # [전역] 제목 라벨 화면 배치·여백
# [전역] 위젯 배치 구분용 빈 줄
entry = tk.Entry(root, width=30, font=("맑은 고딕", 11))  # [전역] 할 일 입력창 위젯 생성
entry.pack(pady=4)  # [전역] 입력창 화면 배치·여백
entry.bind("<Return>", lambda event: add_task())  # [전역] Enter 키로도 추가되게 연결
# [전역] 위젯 배치 구분용 빈 줄
button_frame = tk.Frame(root)  # [전역] 버튼 묶음용 프레임 생성
button_frame.pack(pady=4)  # [전역] 버튼 프레임 화면 배치
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)  # [전역] [추가] 버튼 생성 및 (0,0) 배치
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3)  # [전역] [완료 표시] 버튼 (0,1) 배치
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3)  # [전역] [삭제] 버튼 생성 및 (0,2) 배치
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4)  # [전역] [완료 항목 지우기] 3열 병합 배치
# [전역] 위젯 배치 구분용 빈 줄
listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))  # [전역] 목록 표시용 리스트박스 생성
listbox.pack(pady=6)  # [전역] 리스트박스 화면 배치·여백
# [전역] 위젯 배치 구분용 빈 줄
status = tk.Label(root, text="", font=("맑은 고딕", 10))  # [전역] 하단 상태 표시 라벨 생성
status.pack(pady=4)  # [전역] 상태 라벨 화면 배치·여백
# [전역] 초기 갱신·실행부 구분
refresh_list()  # [전역] 시작 시 초기 화면 1회 갱신
root.mainloop()  # [전역] 창 닫힐 때까지 이벤트 루프 실행