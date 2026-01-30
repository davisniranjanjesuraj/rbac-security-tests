# 🔐 Role-Based Access Control (RBAC) Security Testing Framework

##  Project Overview
This project validates **Role-Based Access Control (RBAC)** enforcement for a banking-style backend system.  
It ensures that users with different roles (Admin, RM, Ops, Customer) can access **only authorized endpoints** and are blocked from unauthorized actions.

The framework is designed to demonstrate **security testing skills required in BFSI systems**.

---

##  Scope of Testing
- Authentication using token-based authorization
- Authorization checks across multiple user roles
- Positive and negative access control scenarios
- Backend-only security validation (no UI dependency)

---

##  Roles Covered
| Role      | Permissions Tested |
|----------|-------------------|
| Admin    | Access admin dashboard |
| RM       | Restricted from admin routes |
| Ops      | Cannot approve loans |
| Customer | Can view own account only |

---

## 🛠 Tech Stack
- **Python 3.10**
- **Flask** (Mock RBAC API)
- **PyTest** (Test execution)
- **Requests** (API calls)
- **JWT-style token validation (mock)**
- **pytest-html** (Reporting)

---

## Author
Davis Niranjan
QA | Automation | Security Testing

---