class FitnessClass:
    gym_title = "Power Gym"
    capacity_limit = 3
    class_count = 0

    def __init__(self, class_name, coach):
        self.class_name = class_name
        self.coach = coach
        self.participants = []
        FitnessClass.class_count += 1

    def enroll(self, name):
        if len(self.participants) < FitnessClass.capacity_limit:
            self.participants.append(name)
            print(f"Added {name} to {self.class_name}")
        else:
            print("Class is full")

    def remove_member(self, name):
        if name in self.participants:
            self.participants.remove(name)
            print(f"Removed {name} from {self.class_name}")
        else:
            print("Participant not found")

    def show_class(self):
        print(
            f"Class: {self.class_name}, "
            f"Instructor: {self.coach}, "
            f"Gym: {FitnessClass.gym_title}"
        )


yoga = FitnessClass("Yoga", "Malika")
yoga.show_class()
yoga.enroll("Ali")
yoga.enroll("Vali")
yoga.enroll("Gulnora")
yoga.enroll("Rustam")
yoga.remove_member("Vali")
yoga.remove_member("Sarvar")

print(f"Total classes: {FitnessClass.class_count}")