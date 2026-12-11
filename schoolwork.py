class StudentRecord:
    def __init__(self, student_id, name, scores):
        self.student_id = student_id    # integer
        self.name = name                # string
        self.scores = scores            # list of 3 integers

    def average(self):
        return (self.scores[0] + self.scores[1] + self.scores[2]) / 3

    def update_score(self, test_number, new_score):
        # test_number is 1..3
        index = test_number - 1
        if 0 <= index < len(self.scores):
            self.scores[index] = new_score

#your code starts here
students = []
for i in range(3):
    newscores = []
    id = int(input("Enter student id: "))
    name = input("Enter name: ")
    score1 = int(input(f"Enter score 1: "))
    newscores.append(score1)
    score2 = int(input(f"Enter score 2: "))
    newscores.append(score2)
    score3 = int(input("Enter score 3: "))
    newscores.append(score3)
    students.append(StudentRecord(id,name,newscores))

newid = int(input("Enter id to find: "))
for i in range(0,3):
    if newid == students[i].student_id:
        print(f"Name: {students[i].name}")
        print(f"Average: {students[i].average():.1f}")
        score1new = int(input("Enter new score for test 1: "))
        students[i].scores[0] = score1new
        print(f"Updated scores: {students[i].scores}")