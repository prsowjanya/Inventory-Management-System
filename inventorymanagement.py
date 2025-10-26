# Class to represent a work-study job
class WorkStudyPosition:
    def _init_(self, job_id, job_title, description):
        self.job_id = job_id
        self.job_title = job_title
        self.description = description
    
    def _str_(self):
        return f"Job ID: {self.job_id}, Title: {self.job_title}, Description: {self.description}"

# Class to represent a student
class Student:
    def _init_(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.assigned_jobs = []
    
    def assign_job(self, job):
        self.assigned_jobs.append(job)
    
    def _str_(self):
        job_list = ', '.join([job.job_title for job in self.assigned_jobs])
        return f"Student ID: {self.student_id}, Name: {self.name}, Assigned Jobs: {job_list}"

# Class to manage the system
class WorkStudySystem:
    def _init_(self):
        self.jobs = {}  # Dictionary to store jobs
        self.students = {}  # Dictionary to store students
        self.performance = {}  # Dictionary to track student performance
    
    # CRUD operations for jobs
    def create_job(self):
        job_id = int(input("Enter Job ID: "))
        job_title = input("Enter Job Title: ")
        description = input("Enter Job Description: ")
        if job_id in self.jobs:
            print(f"Job ID {job_id} already exists.")
        else:
            job = WorkStudyPosition(job_id, job_title, description)
            self.jobs[job_id] = job
            print(f"Job {job_title} created.")
    
    def view_jobs(self):
        if not self.jobs:
            print("No jobs available.")
        else:
            for job in self.jobs.values():
                print(job)
    
    def delete_job(self):
        job_id = int(input("Enter Job ID to delete: "))
        if job_id in self.jobs:
            del self.jobs[job_id]
            print(f"Job ID {job_id} deleted.")
        else:
            print(f"Job ID {job_id} does not exist.")
    
    # Create and store a student
    def create_student(self):
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        if student_id in self.students:
            print(f"Student ID {student_id} already exists.")
        else:
            student = Student(student_id, name)
            self.students[student_id] = student
            print(f"Student {name} created.")
    
    # Assign a work-study job to a student
    def assign_work_study_jobs(self):
        student_id = int(input("Enter Student ID: "))
        job_id = int(input("Enter Job ID: "))
        if job_id not in self.jobs:
            print(f"Job ID {job_id} does not exist.")
        elif student_id not in self.students:
            print(f"Student ID {student_id} does not exist.")
        else:
            job = self.jobs[job_id]
            student = self.students[student_id]
            student.assign_job(job)
            print(f"Assigned {job.job_title} to {student.name}.")
    
    # Track job performance for a student
    def track_job_performance(self):
        performance_id = int(input("Enter Performance ID: "))
        student_id = int(input("Enter Student ID: "))
        job_id = int(input("Enter Job ID: "))
        feedback = input("Enter Feedback: ")
        if student_id not in self.students or job_id not in self.jobs:
            print("Invalid student or job ID.")
            return
        self.performance[performance_id] = {
            'job_id': job_id,
            'student_id': student_id,
            'feedback': feedback
        }
        print(f"Performance for student {student_id} in job {job_id} recorded.")
    
    # Display student information
    def view_students(self):
        if not self.students:
            print("No students available.")
        else:
            for student in self.students.values():
                print(student)

# Main function to handle user interactions
def main():
    system = WorkStudySystem()
    
    while True:
        print("\n--- Work-Study Assignment System ---")
        print("1. Create Job")
        print("2. View Jobs")
        print("3. Delete Job")
        print("4. Create Student")
        print("5. Assign Work-Study Job")
        print("6. Track Job Performance")
        print("7. View Students")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            system.create_job()
        elif choice == '2':
            system.view_jobs()
        elif choice == '3':
            system.delete_job()
        elif choice == '4':
            system.create_student()
        elif choice == '5':
            system.assign_work_study_jobs()
        elif choice == '6':
            system.track_job_performance()
        elif choice == '7':
            system.view_students()
        elif choice == '8':
            print("Exiting the system.")
            break
        else:
            print("Invalid choice. Please try again.")

# Running the program
if __name__ == "_main_":
    main()