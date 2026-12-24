print("\033c", end="")
# 2. Total number of unique complaints. 2
# 3. Total number of currently open complaints. 3
# 4. Total number of currently resolved complaints. 4
# 5. Number of duplicate or additional messages against existing tickets. 5
# 6. Number of open complaints per department. 6
# 7. Number of resolved complaints per department. 7
# 8. Overall complaint resolution percentage. 8
# 9. Percentage of the current backlog belonging to each department. 9
# 10. Department with the highest unresolved workload. 10 
# 11. Number of complaints that were resolved and subsequently reopened. 11
# 12. Recommended allocation of the two additional support agents, with justification. 12



support_records = [
    "T001|Delivery|Open",
    "T002|Payments|Open",
    "T003|Refunds|Resolved",
    "T004|Technical Support|Open",
    "T005|Delivery|Open",
    "T006|Payments|Resolved",
    "T007|Refunds|Open",
    "T008|Delivery|Resolved",
    "T009|Technical Support|Open",
    "T010|Delivery|Open",
    "T001|Delivery|Resolved",
    "T011|Payments|Open",
    "T012|Refunds|Open",
    "T013|delivery|OPEN",
    "T014|Technical Support|Resolved",
    "T015|Payments|Open",
    "T003|Refunds|Open",
    "T016|Delivery|Open",
    "T017| Refunds | Open ",
    "T018|Payments|Resolved",
    "T019|Technical Support|Open",
    "T020|Delivery|Open",
    "T002|Payments|Resolved",
    "T021|Refunds|Open",
    "T022|Payments|Open",
    "T023|Delivery|Resolved",
    "T024|Technical Support|Open",
    "T025|Delivery|Open",
    "T005|Delivery|Open",
    "T026|Refunds|Resolved",
    "T027|Payments|Open",
    "T028|Delivery|Open",
    "T029|Technical Support|Resolved",
    "T030|Refunds|Open",
    "T008|Delivery|Open",
    "T031|Payments|Open",
    "T032|Delivery|Open",
    "T033|technical support|open",
    "T034|Refunds|Resolved",
    "T035|Delivery|Open",
    "T007|Refunds|Resolved",
    "T036|Payments|Open",
    "T037|Delivery|Open",
    "T038|Technical Support|Open",
    "T039|Refunds|Open",
    "T040|Delivery|Resolved",
    "T010|Delivery|Resolved",
    "T011|Payments|Resolved",
    "T012|Refunds|Resolved",
    "T014|Technical Support|Open",
    "T015|Payments|Open",
    "T018|Payments|Open",
    "T020|Delivery|Open",
    "T023|Delivery|Open",
    "T025|Delivery|Resolved",
    "T027| Payments | RESOLVED",
    "T030|Refunds|Resolved",
    "T032|Delivery|Open",
    "T034|Refunds|Open",
    "T036|Payments|Resolved",
    "T038|Technical Support|Resolved",
    "T040|Delivery|Open",
    "T003|Refunds|Resolved",
    "T001|Delivery|Open",
    "T002|Payments|Open",
    "T007|Refunds|Open",
    "T009|Technical Support|Resolved",
    "T016|Delivery|Resolved",
    "T019|Technical Support|Open",
    "T021|Refunds|Resolved",
    "T024|Technical Support|Open",
    "T028|Delivery|Open",
    "T031|Payments|Resolved",
    "T035|Delivery|Open",
    "T039|Refunds|Resolved",
    " t001 | DELIVERY | OPEN ",
    "T006|Refunds|Open",
    "T022|Technical Support|Open",
    "T013|DELIVERY|Resolved",
    "T017|Refunds|Open"
]


total_messages = len(support_records)
uniq_complaint =[]
organised_data = {}
ticket_level_status = []
open_complaint_department = {}
resolved_complaint_department = {}
for complaints in support_records:
    ticket_id = complaints.split("|")[0].lower().strip()
    complaint_status = complaints.split("|")[2].lower().strip()
    department = complaints.split("|")[1].lower().strip()
    if ticket_id not in uniq_complaint:
        uniq_complaint.append(ticket_id)
    
    if ticket_id not in organised_data.keys():
        organised_data[ticket_id] = dict(status=[], dept=[])
        organised_data[ticket_id]['status'].append(complaint_status)
        organised_data[ticket_id]['dept'].append(department)
    elif ticket_id in organised_data.keys():
        organised_data[ticket_id]['status'].append(complaint_status)
        organised_data[ticket_id]['dept'].append(department)

for ticket_id, items in organised_data.items():
    status = items['status']
    department = items['dept']
    additional_msg_per_ticket = len(status) - 1
    # print(f"{ticket_id}: {additional_msg_per_ticket}")
    if status[-1] == 'open'and department[-1] not in open_complaint_department:
        open_complaint_department[department[-1]] = 1
    elif status[-1] == 'open'and department[-1]in open_complaint_department:
        open_complaint_department[department[-1]] += 1

    if status[-1] == 'resolved'and department[-1] not in resolved_complaint_department:
        resolved_complaint_department[department[-1]] = 1
    elif status[-1] == 'resolved'and department[-1]in resolved_complaint_department:
        resolved_complaint_department[department[-1]] += 1

highest_dept_open = max(open_complaint_department, key=open_complaint_department.get)
highest_workload_open = open_complaint_department[highest_dept_open]
highest_unresolved_workload = highest_dept_open, highest_workload_open


percentage_resolution = ((sum(resolved_complaint_department.values())) / (sum (resolved_complaint_department.values()) + sum(open_complaint_department.values())))  * 100

percentage_backlogs = sum(open_complaint_department.values())/ (sum (resolved_complaint_department.values()) + sum(open_complaint_department.values())) *100

    
total_uniq_complaints = len(uniq_complaint)
print(percentage_backlogs)
