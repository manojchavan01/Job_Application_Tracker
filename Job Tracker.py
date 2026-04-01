import os


class JobApplication:
    def __init__(self, company, role, status, date):
        self.company = company
        self.role = role
        self.status = status
        self.date = date

    def __str__(self):
        return f"Company: {self.company}, Role: {self.role}, Status: {self.status}, Date: {self.date}"


class JobTracker:
    def __init__(self, filename="jobs.txt"):
        self.filename = filename
        self.applications = []
        self.load_jobs()

    def load_jobs(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if len(data) == 4:
                        company, role, status, date = data
                        self.applications.append(JobApplication(company, role, status, date))

    def save_jobs(self):
        with open(self.filename, "w") as file:
            for job in self.applications:
                file.write(f"{job.company},{job.role},{job.status},{job.date}\n")

    def add_job(self):
        company = input("Enter company name: ")
        role = input("Enter job role: ")
        status = input("Enter status (Applied/Interview/Rejected/Offer): ")
        date = input("Enter date (YYYY-MM-DD): ")

        self.applications.append(JobApplication(company, role, status, date))
        self.save_jobs()
        print(" Job added successfully!\n")

    def view_jobs(self):
        if not self.applications:
            print("No job applications found.\n")
        else:
            print("\n--- Job Applications ---")
            for i, job in enumerate(self.applications, start=1):
                print(f"{i}. {job}")
            print()

    def search_jobs(self):
        key = input("Enter company or role to search: ").lower()
        found = False

        for job in self.applications:
            if key in job.company.lower() or key in job.role.lower():
                print(job)
                found = True

        if not found:
            print(" Job not found.\n")
        else:
            print()

    def edit_job(self):
        company = input("Enter company name to edit: ")

        for job in self.applications:
            if job.company.lower() == company.lower():
                print("Leave blank if you don't want to change.")

                new_company = input(f"New Company ({job.company}): ") or job.company
                new_role = input(f"New Role ({job.role}): ") or job.role
                new_status = input(f"New Status ({job.status}): ") or job.status
                new_date = input(f"New Date ({job.date}): ") or job.date

                job.company, job.role, job.status, job.date = new_company, new_role, new_status, new_date
                self.save_jobs()
                print(" Job updated successfully!\n")
                return

        print(" Job not found.\n")

    def delete_job(self):
        company = input("Enter company name to delete: ")

        for job in self.applications:
            if job.company.lower() == company.lower():
                self.applications.remove(job)
                self.save_jobs()
                print(" Job deleted successfully!\n")
                return

        print("Job not found.\n")


def main():
    tracker = JobTracker()

    while True:
        print("==== Job Application Tracker ====")
        print("1. Add Job")
        print("2. View Jobs")
        print("3. Search Job")
        print("4. Edit Job")
        print("5. Delete Job")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            tracker.add_job()
        elif choice == "2":
            tracker.view_jobs()
        elif choice == "3":
            tracker.search_jobs()
        elif choice == "4":
            tracker.edit_job()
        elif choice == "5":
            tracker.delete_job()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()