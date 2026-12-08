\# CloudGuard



\## Project Overview



CloudGuard is an automated cloud infrastructure security scanner that detects security misconfigurations in Terraform files using Checkov.



\## Project Objectives



\- Detect cloud infrastructure misconfigurations.

\- Analyze security scan results.

\- Compare results before and after remediation.

\- Provide an interactive security dashboard.

\- Automate security scanning using GitHub Actions.



\## Technologies Used



\- Python

\- Terraform

\- Checkov

\- Streamlit

\- Pandas

\- Git and GitHub

\- GitHub Actions



\## Project Components



| File | Description |

|---|---|

| scanner.py | Automated security scanning |

| analyzer.py | Security results analysis |

| cloudguard.py | Main application |

| dashboard.py | Interactive dashboard |

| requirements.txt | Project dependencies |

| terraform/main.tf | Infrastructure configuration |



\## Security Results



| Metric | Before | After |

|---|---:|---:|

| Passed Checks | 4 | 30 |

| Failed Checks | 11 | 2 |

| Pass Rate | 26.67% | 93.75% |



\- Failed checks reduction: 81.82%.

\- Pass rate improvement: 67.08 percentage points.

\- Fixed issues: 10.



\## Installation and Usage



Run the following commands using Windows PowerShell from the project directory:



1\. Create a virtual environment:



&#x20;  `python -m venv .venv`



2\. Install dependencies:



&#x20;  `.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt`



3\. Run CloudGuard:



&#x20;  `.\\.venv\\Scripts\\python.exe cloudguard.py`



4\. Launch the dashboard:



&#x20;  `.\\.venv\\Scripts\\python.exe -m streamlit run dashboard.py`



\## CI/CD Integration



GitHub Actions automatically scans Terraform files and generates downloadable JSON security reports.



\## Limitations



CloudGuard performs static infrastructure analysis without deploying actual AWS resources.



Two cross-region replication checks remain unresolved. Passing security checks does not guarantee complete infrastructure security.



\## Conclusion



CloudGuard demonstrates how automated security scanning can improve infrastructure configurations and integrate security into the software development lifecycle through DevSecOps.

