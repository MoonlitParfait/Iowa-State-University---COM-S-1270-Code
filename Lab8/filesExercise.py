def convert_file_str(filename) -> str:
    with open(filename, "r") as file:
        lines = file.readlines()

    data = "".join(lines[1:])
    file.close()
    return data


def gurt(filename):
    s_data = convert_file_str(filename)
    formated = []
    temp_store = ""
    for char in s_data:
        if not char == "," and not '\n' in char:

            temp_store += char
        else:
            formated.append(temp_store)
            temp_store = ""
    formated.append(temp_store)
    return formated

def change_yo_functions_fool(student_data, score_data):
    student_list = {}
    for index, obj in enumerate(student_data):
        if index%2==0:
            student_list[obj] = f"{student_data[index+1]}"

    final_pipeline = {}
    for student in student_list:

        grade_count = 0
        total_score = 0
        for index, line in enumerate(score_data):
            if not student == line:
                continue
            grade_count += 1
            total_score += int(score_data[index+2])
        final_pipeline[student] = [student, student_list[student][1:], grade_count, total_score, total_score/grade_count]

    return final_pipeline

def make_yo_own_formated_print_statements_fool(data):
    print("stuff")
    for student in data:
        print(f"{student} {data[student][1]} {data[student][2]} {data[student][3]} {data[student][4]}")

    


def main():
    duper_gurt = gurt("scores.txt")
    gurt_student_data = gurt("students.txt")
    formated = change_yo_functions_fool(duper_gurt, gurt_student_data)
    make_yo_own_formated_print_statements_fool(formated)
 
if __name__ == "__main__":
    main()