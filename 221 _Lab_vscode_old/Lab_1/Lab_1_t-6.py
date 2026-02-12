import sys
data=sys.stdin.readline().strip()
N=int(data)
id_list=[]
id_input=sys.stdin.readline().strip()
id_values=id_input.split()
for value in id_values:
    id_list.append(int(value))
marks=[]
marks_input=sys.stdin.readline().strip()
marks_values=marks_input.split()
for value in marks_values:
    marks.append(int(value))
student=[(id_list[i],marks[i]) for i in range(N)]
def bubblesort(student):
    swap_count=0
    for i in range(len(student)-1):
        for j in range(len(student)-i-1):
            if (student[j][1]<student[j+1][1]==student[j+1][1] and student[j][0]<student[j+1][0]):
                student[j],student[j+1]=student[j+1],student[j]
                swap_count+=1
    return swap_count
swap_count=bubblesort(student)
print(f"minimum swaps:{swap_count}")
for s in student:
    print(f"ID: {s[0]} Mark:{s[1]}")                

