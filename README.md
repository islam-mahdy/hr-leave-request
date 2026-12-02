# HR Leave Request Management

A custom Odoo module designed to manage employee leave requests through a structured approval workflow.

The module allows employees to submit leave requests, track their status, and manage their leave information while providing HR managers with control over the approval and refusal process.

## Overview

Managing employee leave requests is an essential part of Human Resource Management.

This module introduces a dedicated Leave Request Management system that helps organizations organize employee leave applications, validate requested dates, prevent overlapping requests, and control approval operations based on user roles.

## Features

### 1. Leave Request Management

- Create and manage employee leave requests.
- Automatically generate unique request references.
- Assign requests to employees.
- Automatically retrieve employee departments and managers.
- Record leave start and end dates.
- Calculate the requested leave duration.
- Add a reason for each leave request.
- Add internal HR notes.

### 2. Leave Request Workflow

The module implements a structured approval workflow:

| State | Description |
|---|---|
| Draft | Initial leave request |
| Submitted | Request submitted for approval |
| Approved | Request approved by HR manager |
| Refused | Request refused by HR manager |
| Cancelled | Draft request cancelled |

Workflow operations are implemented using Python methods with validation of allowed state transitions.

### 3. Leave Request Types

A dedicated model manages leave request types.

Each type includes:

- Leave Type Name.
- Unique Reference Code.
- Requires Allocation option.
- Active / Archived status.

Examples:
- Annual Leave
- Sick Leave
- Emergency Leave
- Unpaid Leave
- Personal Leave

### 4. Automatic Sequence Generation

The module uses Odoo's `ir.sequence` to generate unique references.

Example Leave Request References:

```text
LV-RQ/2026/00001
LV-RQ/2026/00002
LV-RQ/2026/00003
```

Example Leave Type References:

```text
LV-TY/2026/00001
LV-TY/2026/00002
```

### 5. Date Validation

The module implements business validation rules:

- Prevent employees from requesting leave in the past.
- Allow HR managers to handle past-date requests.
- Validate that the start date is not after the end date.
- Detect overlapping leave requests for the same employee.
- Exclude cancelled and refused requests from overlap validation.

### 6. Automatic Leave Duration

The requested leave duration is calculated automatically using a computed field.

The calculation depends on the difference between the start and end dates.

### 7. Security & Access Control

The module introduces two security groups:

**Leave Request User**
- Access to leave requests based on record rules.
- Create and manage permitted requests.
- Submit draft requests.
- Cancel draft requests.
- Read leave request types.

**Leave Request Manager**
- Access to all leave requests.
- Approve submitted requests.
- Refuse submitted requests.
- Manage leave request types.
- Create, edit, and delete leave request types.

Security implementation includes:
- Access Control Lists (ACLs).
- Record Rules.
- Security Groups.
- Group Inheritance using `implied_ids`.
- Server-side permission validation.

### 8. HR Integration

The module integrates with Odoo's HR application.

Employee-related information includes:
- Employee.
- Department.
- Direct Manager.

The department and manager information are automatically retrieved from the selected employee.

### 9. Chatter & Tracking

The main model inherits:

```python
_inherit = [
    'mail.thread',
    'mail.activity.mixin'
]
```

Important fields use tracking to maintain a history of changes.

## Technical Implementation

| Component | Odoo Technology |
|---|---|
| Main Model | `models.Model` |
| Leave Type Model | `models.Model` |
| ORM | Odoo ORM |
| Model Relationships | Many2one / Related Fields |
| Computed Fields | `@api.depends` |
| Validation | `@api.constrains` |
| Multi-record Creation | `@api.model_create_multi` |
| Sequence Generation | `ir.sequence` |
| Workflow | Python Object Methods |
| Security | ACLs + Record Rules |
| UI | XML Views |
| Search | Search Filters |
| Grouping | Group By |
| Tracking | `mail.thread` |
| Activities | `mail.activity.mixin` |

## Module Structure

```text
hr_leave_request/
│
├── __init__.py
├── __manifest__.py
│
├── models/
│   ├── __init__.py
│   ├── hr_leave_request.py
│   └── hr_leave_request_type.py
│
├── security/
│   ├── security.xml
│   └── ir.model.access.csv
│
├── data/
│   └── sequence.xml
│
└── views/
    ├── hr_leave_request_views.xml
    └── hr_leave_request_type_views.xml
```

## Dependencies

- `base`
- `hr`
- `mail`

## Installation

1. Clone or download the repository.
2. Copy the module into your custom addons directory.
3. Restart the Odoo server.
4. Update the Apps List.
5. Search for HR Leave Request.
6. Install the module.

## Learning Objectives

This project demonstrates practical Odoo development concepts:

- Designing custom HR business models.
- Working with Odoo ORM.
- Implementing business workflows.
- Creating computed and related fields.
- Using Python constraints.
- Preventing overlapping date requests.
- Generating references using sequences.
- Implementing role-based security.
- Understanding ACLs and Record Rules.
- Integrating custom modules with Odoo HR.
- Tracking changes using the Chatter framework.
- Building search filters and Group By options.

## Technologies

- Python
- Odoo
- PostgreSQL
- XML
- Odoo ORM
- Git & GitHub

## Developer

**Islam Mahdy**

Odoo Developer

GitHub: https://github.com/islam-mahdy