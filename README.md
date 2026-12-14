# CloudGuard

## Project Overview

CloudGuard is an automated cloud infrastructure security scanner that detects security misconfigurations in Terraform files using Checkov.

The project provides automated scanning, security analysis, an interactive dashboard, and CI/CD integration.

## Project Objectives

- Detect infrastructure security misconfigurations.
- Analyze security scan results.
- Compare results before and after remediation.
- Provide an interactive security dashboard.
- Generate downloadable security reports.
- Integrate automated security scanning with GitHub Actions.

## Technologies Used

- Python 3.13
- Terraform
- Checkov 3.3.30
- Streamlit 1.68.0
- Pandas
- Git
- GitHub
- GitHub Actions

## Project Structure

| File | Description |
|---|---|
| scanner.py | Automated security scanning |
| analyzer.py | Security results analysis |
| cloudguard.py | Main application |
| dashboard.py | Interactive security dashboard |
| requirements.txt | Project dependencies |
| terraform/main.tf | Infrastructure configuration |
| reports/before.json | Initial security report |
| reports/after.json | Remediation security report |
| reports/latest.json | Latest generated scan report |
| .github/workflows/security-scan.yml | Automated CI security scanning |

## Security Results

| Metric | Before | After |
|---|---:|---:|
| Total Checks | 15 | 32 |
| Passed Checks | 4 | 30 |
| Failed Checks | 11 | 2 |
| Pass Rate | 26.67% | 93.75% |

### Remediation Summary

- Fixed Issues: 10
- Remaining Issues: 1
- New Issues: 1
- Unverified Issues: 0
- Failed Checks Reduction: 81.82%
- Pass Rate Improvement: 67.08 percentage points

## Installation and Usage

### Prerequisites

- Windows operating system
- Python 3.13
- Git
- Internet connection for dependency installation

Python 3.13.14 was successfully used during final testing.

### Step 1: Clone the Repository

```powershell
git clone https://github.com/noor7b/CloudGuard.git
cd CloudGuard
```

Repository access is required because the repository is private.

### Step 2: Create a Virtual Environment

```powershell
py -3.13 -m venv .venv
```

### Step 3: Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4: Run CloudGuard

```powershell
.\.venv\Scripts\python.exe cloudguard.py
```

This command performs the security scan, generates the latest report, and analyzes the results.

### Step 5: Launch the Dashboard

```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address localhost --server.port 8502
```

Open the following address in your browser:

http://localhost:8502

## Dashboard Features

- Automated security scanning
- Security overview
- Before and after comparison
- Security findings
- Remediation summary
- Downloadable JSON reports

## CI/CD Integration

GitHub Actions automatically runs Checkov when changes are pushed to the main branch or when a pull request is created.

The workflow generates a downloadable JSON security report.

The workflow reports failure when security checks fail, while still attempting to upload the generated report.

## Testing

| Test Case | Result |
|---|---|
| Automated Security Scan | PASS |
| Report Generation | PASS |
| Results Analysis | PASS |
| Dashboard Display | PASS |
| Missing Report Handling | PASS |
| Invalid JSON Handling | PASS |
| Scan Failure Detection | PASS |
| Previous Report Protection | PASS |
| GitHub Actions Integration | PASS |
| CI Report Download | PASS |
| Fresh Repository Installation | PASS |
| Final Dashboard Launch | PASS |

During final testing, Python 3.15 caused a dependency installation failure. Using Python 3.13 resolved the installation issue.

A Windows Application Control restriction temporarily blocked a Pandas component. A subsequent import and dashboard launch succeeded without disabling security settings. The reason the restriction stopped occurring was not established.

## Limitations

- CloudGuard performs static analysis of Terraform configurations.
- No actual AWS resources are deployed.
- Two cross-region replication checks remain unresolved.
- Passing security checks does not guarantee complete infrastructure security.
- The number of evaluated checks increased after remediation because additional resources were introduced.
- Local application testing was performed on Windows.

## Conclusion

CloudGuard demonstrates how automated security scanning, remediation analysis, interactive visualization, and CI/CD integration can improve cloud infrastructure configuration practices through DevSecOps.

## Project Documentation

- [Abstract and User Guide](docs/CloudGuard_Abstract.pdf)
- [Academic Project Report](docs/CloudGuard_Academic_Report.pdf)
- [Project Presentation](docs/CloudGuard_Presentation.pptx)