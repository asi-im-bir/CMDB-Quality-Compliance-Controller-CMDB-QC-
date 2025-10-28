# 🛡️ CMDB Quality & Compliance Controller (CMDB-QC)

> **Automated GRC and Security Compliance Validation for ISO 27001 & NIS 2**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![ISO 27001](https://img.shields.io/badge/Framework-ISO%2027001-orange.svg)]()
[![NIS 2](https://img.shields.io/badge/Directive-NIS%202-blueviolet.svg)]()

---

## 📚 Table of Contents
- [🎯 Project Goal](#-project-goal)
- [💡 Real-World Problem](#-real-world-problem)
- [💻 Technology Stack](#-technology-stack)
- [⚙️ How the Code Works](#️-how-the-code-works)
- [📊 Key Deliverables](#-key-deliverables)
- [✅ Solved Compliance Challenges](#-solved-compliance-challenges)
- [🚀 ISO 27001 Alignment Roadmap](#-iso27001-alignment-roadmap)
- [🧠 Integrations](#-integrations)
- [🔍 ISO 27001 Alignment Matrix](#-iso27001-alignment-matrix)
- [🚀 Future Enhancements](#-future-enhancements)
- [🧮 Achievements & Metrics](#-achievements--metrics)
- [📁 Deliverables](#-deliverables)
- [🧩 Summary](#-summary)

---

## 🎯 Project Goal

The **CMDB-QC** project automates key **Governance, Risk & Compliance (GRC)** checks that ensure data integrity, accountability, and regulatory alignment with  
**ISO/IEC 27001** and the **NIS 2 Directive**.

It identifies and reports **data quality failures** in a corporate CMDB that translate directly into **security and compliance risks**, replacing manual spreadsheet audits with continuous, automated validation.

---

## 💡 Real-World Problem

| Problem | Regulatory Impact | CMDB-QC Solution |
|----------|------------------|------------------|
| **Missing Accountability** | NIS 2 Corporate Accountability — unowned critical assets create liability. | Automated detection of assets missing owners. |
| **Control Drift (Overdue Reviews)** | ISO 27001 Continual Improvement — missed security reviews degrade posture. | Automatic flagging of assets overdue for review (> 90 days). |

---

## 💻 Technology Stack

| Component | Description |
|------------|-------------|
| **Core Language** | Python 3 |
| **Libraries** | Pandas, NumPy, datetime |
| **Simulation** | Synthetic CMDB data generation (demo mode) |
| **Output** | Actionable CSV compliance reports |
| **Optional Integrations** | JIRA Assets / ServiceNow, Power BI, MS Teams, Slack |

---

## ⚙️ How the Code Works

1. **Data Generation** → creates ~45 synthetic CMDB assets.  
2. **Pre-Processing** → standardizes missing fields (e.g., replaces `NaN` with `"MISSING"`).  
3. **Check 1 – Missing Owner** → filters high-criticality assets with no assigned owner.  
4. **Check 2 – Review Overdue** → flags assets with last-review date older than 90 days.  
5. **Reporting** → saves two structured CSV reports to `/Compliance_Reports/`.

---

## 📊 Key Deliverables

| File | Description |
|------|--------------|
| **`REPORT_1_Missing_Owner_CRITICAL_xxxx.csv`** | High-criticality assets missing owners. |
| **`REPORT_2_Review_Overdue_xxxx.csv`** | Assets overdue for control or security review. |

---

## ✅ Solved Compliance Challenges

| Compliance Gap | Compliance Framework |
|----------------|----------------------|
| **1. Missing Accountability (Owner Gap)** | **NIS 2 Directive** (Corporate Accountability) · **ISO 27001 A.8.1.2** |
| **2. Control Maintenance Failure (Review Overdue)** | **ISO 27001 A.10.1 – Continual Improvement & Audit Prep** |

---

## 🚀 ISO27001 Alignment Roadmap

<details>
<summary>📘 Click to expand ISO 27001 alignment plan</summary>

### 1️⃣ Asset Classification Integration (A.8.2.1)
- Add “Classification” field (Confidential / Internal / Public).  
- Auto-flag missing classifications → notify owner.  
✅ Evidence: Classification completeness report.

### 2️⃣ Ownership Verification (A.8.1.2)
- Schedule “Ownership Attestation” tasks via JIRA/MS Teams.  
✅ Evidence: Owner confirmation log & audit trail.

### 3️⃣ Lifecycle Management (A.8.3)
- Automate asset states: Procured → Active → Retired → Disposed.  
✅ Evidence: Lifecycle status & disposal records.

### 4️⃣ Acceptable Use Policy Compliance (A.8.1.3)
- Validate HR AUP acknowledgements; alert non-signers.  
✅ Evidence: AUP acknowledgment table.

### 5️⃣ Risk Assessment & Control Mapping (A.18.2)
- Link each asset to Risk ID + ISO Control Ref.  
✅ Evidence: Control coverage report & risk map.

### 6️⃣ Continuous Audit Reporting
- Monthly audit-ready PDF/XLSX combining all verification data.  
✅ Evidence: Timestamped audit trail.
</details>

---

## 🧠 Integrations

| System | Purpose |
|---------|----------|
| **JIRA Assets / Insight** | Core CMDB and automation workflows |
| **MS Teams / Slack Bot** | Ownership reminders & attestations |
| **Power BI / Grafana** | Compliance KPI visualization |
| **HR / AD Systems** | Owner identity sync & AUP verification |
| **ServiceNow / Risk Register** | Risk mapping and evidence feed |

---

## 🔍 ISO 27001 Alignment Matrix

| ISO 27001 Clause | CMDB-QC / CMBD Feature | Status |
|------------------|------------------------|--------|
| **A.8.1.1 – Inventory of Assets** | Asset verification automation | ✅ Implemented |
| **A.8.1.2 – Ownership of Assets** | Ownership attestation workflow | ⚙️ Planned |
| **A.8.2.1 – Classification of Information** | Classification validation automation | ⚙️ Planned |
| **A.8.3 – Media Handling & Disposal** | Lifecycle & disposal tracking | ⚙️ Planned |
| **A.18.2 – Compliance Evidence** | Audit-ready reporting | ⚙️ Planned |

---

## 🚀 Future Enhancements

| Enhancement | Goal | Method |
|--------------|------|--------|
| **AI Risk Intelligence** | Generate risk statements for findings | Integrate GPT/Claude API |
| **Live Data Integration** | Real-time continuous monitoring | Replace synthetic data with ServiceNow/JIRA API |
| **Automated Remediation** | Close loop from detection → fix | Create JIRA tickets / email alerts automatically |

---

## 🧮 Achievements & Metrics

| Achievement | Technical Action | Outcome |
|--------------|------------------|----------|
| **Automated Quality Control** | Used Python + Pandas for data cleaning | 100 % reduction in manual filtering |
| **Foundational Compliance** | Implemented two core checks | 5 critical gaps and 24 overdue reviews detected |
| **Actionable Reporting** | Clean CSV report generation | Audit-ready lists for Security Teams |
| **Resilience & Debugging** | Fixed date handling and ValueErrors | Improved robustness for real data |

---

## 📁 Deliverables

- 🐍 Python Automation Scripts (`cmdb_qc.py`, `demo_data.py`)  
- 📊 Compliance Reports (`/Compliance_Reports/*.csv`)  
- 📘 ISO 27001 Alignment Documentation  
- 📈 Optional Power BI Dashboard Template  

---

## 🧩 Summary

The **CMDB-QC** project is a **hands-on GRC Automation & Security Engineering** showcase combining:

- Python-based compliance analytics  
- ISO 27001 Asset Management control logic  
- Real-world data quality automation  

> ⚙️ *From spreadsheets → smart compliance: CMDB-QC brings continuous ISO 27001 & NIS 2 readiness to life.*

---

<p align="center">
  <b>📎 Author:</b> Your Name | <a href="https://www.linkedin.com/in/yourprofile">LinkedIn</a> | <a href="mailto:your@email.com">Email</a>
</p>
