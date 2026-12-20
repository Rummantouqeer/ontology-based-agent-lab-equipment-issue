from pathlib import Path
from owlready2 import get_ontology

# Load facts from the OWL ontology; no domain facts are hardcoded here.
ontology_file = Path(__file__).with_name("lab_equipment_issue.owl").resolve()
onto = get_ontology(str(ontology_file)).load()

def first_value(value):
    if isinstance(value, list):
        return value[0] if value else None
    return value


def decide(student_name, equipment_name):
    student = onto[student_name]
    equipment = onto[equipment_name]

    # R1: Class membership.
    if not isinstance(student, onto.Student):
        return "BLOCKED", "R1", "Requester is not a Student"

    # R2: Equipment condition.
    if first_value(equipment.isDamaged) is True:
        return "BLOCKED", "R2", "Equipment is damaged"

    # R3: Supervisor approval.
    if first_value(equipment.supervisorApproved) is not True:
        return "BLOCKED", "R3", "Supervisor approval has not been given"

    # R4: Equipment stock.
    quantity = first_value(equipment.quantityAvailable)
    if quantity is None or quantity <= 0:
        return "BLOCKED", "R4", "No equipment units are available"

    # R5: Object-property rule.
    # Student must be authorized for the lab where the equipment is stored.
    equipment_labs = list(equipment.storedIn)
    student_labs = list(student.authorizedForLab)
    if not equipment_labs or not student_labs or not any(
        lab in student_labs for lab in equipment_labs
    ):
        return "BLOCKED", "R5", "Student is not authorized for the equipment's laboratory"

    return "ALLOWED", "DEFAULT", "No blocking rule fired"


if __name__ == "__main__":
    test_cases = [
        ("Visitor1", "Equipment5", "BLOCKED", "R1"),
        ("Student1", "Equipment1", "BLOCKED", "R2"),
        ("Student2", "Equipment2", "BLOCKED", "R3"),
        ("Student3", "Equipment3", "BLOCKED", "R4"),
        ("Student4", "Equipment4", "BLOCKED", "R5"),
        ("Student5", "Equipment5", "ALLOWED", "DEFAULT"),
        ("Student6", "Equipment5", "ALLOWED", "DEFAULT"),
    ]

    print("LAB EQUIPMENT ISSUE KNOWLEDGE-BASED AGENT")
    print("-" * 112)
    print(f"{'Input':<28}{'Expected':<14}{'Actual':<14}{'Rule':<12}{'Reason'}")
    print("-" * 112)

    for student_name, equipment_name, expected, expected_rule in test_cases:
        decision, rule, reason = decide(student_name, equipment_name)
        request = f"{student_name}, {equipment_name}"
        print(f"{request:<28}{expected:<14}{decision:<14}{rule:<12}{reason}")
        assert decision == expected, f"{request}: expected {expected}, got {decision}"
        assert rule == expected_rule, f"{request}: expected {expected_rule}, got {rule}"

    print("-" * 112)
    print("All test cases passed.")
