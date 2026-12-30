# Project Test Cases

## IAM Tests

| Test ID | Test | Expected Result |
|---|---|---|
| IAM-01 | Read employee CSV | Employee records imported |
| IAM-02 | Match employee roles | Approved role found |
| IAM-03 | Detect Admin-Users on Finance Analyst | Finding generated |
| IAM-04 | Detect terminated employee | Review finding generated |
| IAM-05 | Export audit results | CSV file generated |

## Cloud Log Analysis Tests

| Test ID | Test | Expected Result |
|---|---|---|
| CLOUD-01 | Read JSON file | Four events imported |
| CLOUD-02 | Detect failed login | Two findings |
| CLOUD-03 | Detect PutUserPolicy | One finding |
| CLOUD-04 | Detect GetObject | One finding |
| CLOUD-05 | Export findings | CSV file generated |

## SOC Documentation Tests

| Test ID | Test | Expected Result |
|---|---|---|
| SOC-01 | Build incident timeline | Four events ordered |
| SOC-02 | Identify key identities | finance-user and ops-admin |
| SOC-03 | Document risk | Risks and scores explained |
| SOC-04 | Map ATT&CK concepts | Potential mappings documented |
| SOC-05 | Create remediation plan | Corrective actions documented |
