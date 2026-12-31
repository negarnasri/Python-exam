try:
    file = open("attendance.txt", "w")

    students = [
        "Ali:Hazere\n",
        "Sara:Ghayeb\n",
        "Reza:Hazere\n",
        "Negar:Ghayeb\n"
    ]

    file.writelines(students)

    file.close()

    file = open("attendance.txt", "r")

    content = file.read()

    file.close()

    count = content.count("Ghayeb")

    print("Attendance List:")
    print(content)

    print("Tedad Daneshjooyan Ghayeb:", count)

except Exception as error:
    print("Error dar kar ba file:", error)