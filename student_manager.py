
def calculate_average(grades):
    if len(grades) == 0:
        raise ValueError("La liste de notes est vide")
    return sum(grades) / len(grades)


def get_mention(average):
    if average < 10:
        return "Échec"
    elif average < 12:
        return "Passable"
    elif average < 14:
        return "Assez bien"
    elif average < 16:
        return "Bien"
    elif average < 18:
        return "Très bien"
    else:
        return "Excellent"


def is_admitted(average):
    return average >= 10


def validate_grades(grades):
    if len(grades) == 0:
        return False
    for g in grades:
        if g < 0 or g > 20:
            return False
    return True

def test_average_10_admitted(self):
        self.assertTrue(is_admitted(calculate_average([10, 10, 10])))

if __name__ == "__main__":
    notes = [12, 15, 18]
    average = calculate_average(notes)
    print("Moyenne :", average)
    print("Mention :", get_mention(average))
    print("Admis :", is_admitted(average))
    print("Notes valides :", validate_grades(notes))