KRR ASSIGNMENT 3 — AGENT 3: LAB EQUIPMENT ISSUE AGENT

1. DOMAIN AND REQUEST
Domain: Lab equipment issue.
Request decided: May student s borrow equipment e?
The agent checks student class membership, equipment condition, supervisor approval, available quantity, and lab authorization.

2. ONTOLOGY
Ontology IRI: http://ist.edu.pk/lab-equipment-issue.owl
Format: RDF/XML (.owl)

Classes:
- Person
- Student (subclass of Person)
- RegisteredStudent (subclass of Student)
- UnregisteredStudent (subclass of Student)
- LabEquipment
- AvailableEquipment (subclass of LabEquipment)
- DamagedEquipment (subclass of LabEquipment)
- Laboratory
- Supervisor

Disjoint pairs:
- RegisteredStudent and UnregisteredStudent.
- AvailableEquipment and DamagedEquipment.

Data properties:
- quantityAvailable: LabEquipment -> integer
- isDamaged: LabEquipment -> boolean
- supervisorApproved: LabEquipment -> boolean
- studentYear: Student -> integer
- labName: Laboratory -> string

Object properties:
- requestsEquipment: Student -> LabEquipment
- storedIn: LabEquipment -> Laboratory
- authorizedForLab: Student -> Laboratory

Individuals:
- Visitor1
- Student1, Student2, Student3, Student4, Student5, Student6
- Equipment1, Equipment2, Equipment3, Equipment4, Equipment5
- AI_Lab, Chemistry_Lab
- Supervisor1, Supervisor2

3. EXACTLY FIVE RULES (English and logical form)

R1 — Student class membership:
English: If the requester is not a Student, block the equipment request.
Logic: ¬Student(s) -> BLOCKED(s,e)

R2 — Equipment condition:
English: If the requested equipment is damaged, block the request.
Logic: Student(s) ∧ requestsEquipment(s,e) ∧ isDamaged(e)=true -> BLOCKED(s,e)

R3 — Supervisor approval:
English: If supervisor approval has not been given for the requested equipment, block the request.
Logic: requestsEquipment(s,e) ∧ supervisorApproved(e)=false -> BLOCKED(s,e)

R4 — Available quantity:
English: If the requested equipment has no available units, block the request.
Logic: requestsEquipment(s,e) ∧ quantityAvailable(e)<=0 -> BLOCKED(s,e)

R5 — Lab authorization (object-property rule):
English: If the student is not authorized for the laboratory where the requested equipment is stored, block the request.
Logic: requestsEquipment(s,e) ∧ storedIn(e,l) ∧ ¬authorizedForLab(s,l) -> BLOCKED(s,e)

Default outcome (not a sixth rule): If none of the five rules blocks the request, return ALLOWED.

4. CONFLICT RESOLUTION
Priority order: R1 -> R2 -> R3 -> R4 -> R5.
The first blocking rule wins. Later rules are not checked after a blocking decision.

5. PYTHON AGENT
File: agent.py
Library: Owlready2
The program loads lab_equipment_issue.owl and reads facts from the ontology. It does not recreate ontology facts in Python.

Install:
pip install owlready2

Run from this folder:
python agent.py

6. TEST CASES
Seven test cases are included:
- Visitor1 + Equipment5 tests R1.
- Student1 + Equipment1 tests R2.
- Student2 + Equipment2 tests R3.
- Student3 + Equipment3 tests R4.
- Student4 + Equipment4 tests R5.
- Student5 + Equipment5 tests the ALLOWED default.
- Student6 + Equipment5 provides an additional ALLOWED case.

The Python program prints input, expected output, actual output, and the rule that fired. It checks expected against actual using assertions.

7. PROTÉGÉ / HERMIT CHECK
Open lab_equipment_issue.owl in Protégé.
Run Reasoner -> HermiT -> Start reasoner.
Confirm that the ontology is consistent and capture a screenshot.
Also capture the class hierarchy, properties, and individuals for the report.

8. ASSIGNMENT REPORT MATERIAL
For this agent, include:
- Agent name, domain, and group member leading it.
- Screenshot of Protégé class hierarchy.
- Lists of classes, properties, and individuals.
- Five English rules and five logical rules.
- Conflict-resolution order.
- Test-case table with input, expected output, actual output, and rule fired.
- Screenshot of the running Python output.

NOTE
This is a classroom knowledge-based demonstration using fictional data. It does not track real equipment or issue actual borrowing permissions.
